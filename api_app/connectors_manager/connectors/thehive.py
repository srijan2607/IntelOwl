# This file is a part of IntelOwl https://github.com/intelowlproject/IntelOwl
# See the file 'LICENSE' for copying permission.

from typing import Dict, List
from unittest.mock import patch

from django.conf import settings

from api_app import helpers
from api_app.choices import Classification
from api_app.connectors_manager.classes import Connector
from api_app.connectors_manager.exceptions import (
    ConnectorConfigurationException,
    ConnectorRunException,
)
from tests.mock_utils import if_mock_connections

# Type mapping from IntelOwl classification to TheHive observable dataType
INTELOWL_THEHIVE_TYPE_MAP = {
    Classification.IP: "ip",
    Classification.DOMAIN: "domain",
    Classification.URL: "url",
    Classification.HASH: "hash",
    Classification.GENERIC: "other",
}


class TheHive(Connector):
    """
    TheHive connector for exporting threat intelligence to TheHive platform.

    Supports creating Alerts or Cases with associated observables.
    TheHive is an open-source Security Incident Response Platform (SIRP).

    Documentation: https://thehive-project.github.io/TheHive4py/
    """

    # Configuration parameters
    ssl_verify: bool
    mode: str  # "alert" or "case"
    severity: int  # 1=Low, 2=Medium, 3=High, 4=Critical
    tlp: int  # 0=CLEAR, 1=GREEN, 2=AMBER, 3=AMBER+STRICT, 4=RED
    pap: int  # 0=CLEAR, 1=GREEN, 2=AMBER, 3=RED
    tags: List[str]
    case_template: str
    alert_type: str
    alert_source: str
    include_analyzer_results: bool

    # Secret parameters (underscore prefix)
    _url_key_name: str
    _api_key_name: str

    def config(self, runtime_configuration: Dict):
        """Set default values for optional parameters."""
        super().config(runtime_configuration)

        # Set defaults if not configured
        if self.ssl_verify is None:
            self.ssl_verify = True
        if self.mode is None:
            self.mode = "alert"
        if self.severity is None:
            self.severity = 2
        if self.tlp is None:
            self.tlp = 2
        if self.pap is None:
            self.pap = 2
        if self.tags is None:
            self.tags = []
        if self.case_template is None:
            self.case_template = ""
        if self.alert_type is None:
            self.alert_type = "IntelOwl"
        if self.alert_source is None:
            self.alert_source = "IntelOwl"
        if self.include_analyzer_results is None:
            self.include_analyzer_results = True

    def before_run(self):
        """Validate configuration before execution."""
        super().before_run()

        # Validate mode
        if self.mode not in ["alert", "case"]:
            raise ConnectorConfigurationException(
                f"Invalid mode '{self.mode}'. Must be 'alert' or 'case'."
            )

        # Validate severity (1-4)
        if not 1 <= self.severity <= 4:
            raise ConnectorConfigurationException(
                f"Invalid severity {self.severity}. Must be 1-4."
            )

        # Validate TLP (0-4)
        if not 0 <= self.tlp <= 4:
            raise ConnectorConfigurationException(
                f"Invalid TLP {self.tlp}. Must be 0-4."
            )

        # Validate PAP (0-3)
        if not 0 <= self.pap <= 3:
            raise ConnectorConfigurationException(
                f"Invalid PAP {self.pap}. Must be 0-3."
            )

    @property
    def observable_type(self) -> str:
        """Map IntelOwl classification to TheHive observable dataType."""
        if self._job.is_sample:
            return "file"

        classification = self._job.analyzable.classification

        if classification == Classification.HASH:
            hash_type = helpers.get_hash_type(self._job.analyzable.name)
            return "hash" if hash_type else "other"

        return INTELOWL_THEHIVE_TYPE_MAP.get(classification, "other")

    @property
    def observable_value(self) -> str:
        """Get the observable value based on job type."""
        if self._job.is_sample:
            return self._job.analyzable.md5
        return self._job.analyzable.name

    @property
    def thehive_tags(self) -> List[str]:
        """Generate combined tag list from job tags and configured tags."""
        combined_tags = list(self.tags) if self.tags else []

        # Add job tags with prefix
        for tag in self._job.tags.all():
            combined_tags.append(f"intelowl:{tag.label}")

        # Add source tag
        if "source:intelowl" not in combined_tags:
            combined_tags.append("source:intelowl")

        return combined_tags

    @property
    def description(self) -> str:
        """Generate formatted description with analyzer summary."""
        desc_parts = [
            f"IntelOwl analysis for {self.observable_type}: {self.observable_value}",
            f"Job ID: {self.job_id}",
        ]

        if self.include_analyzer_results:
            analyzers = list(
                self._job.analyzers_to_execute.all().values_list("name", flat=True)
            )
            if analyzers:
                desc_parts.append(f"Analyzers executed: {', '.join(analyzers)}")

        desc_parts.append(
            f"Analysis time: "
            f"{self._job.received_request_time.strftime('%Y-%m-%d %H:%M:%S UTC')}"
        )

        return "\n".join(desc_parts)

    @property
    def external_link(self) -> str:
        """Return IntelOwl web client URL for the job."""
        return f"{settings.WEB_CLIENT_URL}/jobs/{self.job_id}"

    def _create_client(self):
        """Initialize TheHive API client."""
        from thehive4py import TheHiveApi

        return TheHiveApi(
            url=self._url_key_name.rstrip("/"),
            apikey=self._api_key_name,
            verify=self.ssl_verify,
        )

    def _build_observable(self) -> dict:
        """Build observable data structure for TheHive."""
        observable = {
            "dataType": self.observable_type,
            "data": self.observable_value,
            "message": f"Observable from IntelOwl Job #{self.job_id}",
            "tlp": self.tlp,
            "pap": self.pap,
            "tags": self.thehive_tags,
        }

        # Add file-specific data for samples
        if self._job.is_sample:
            observable["data"] = self._job.analyzable.md5
            observable["message"] = (
                f"File: {self._job.analyzable.name}\n"
                f"MD5: {self._job.analyzable.md5}\n"
                f"SHA1: {self._job.analyzable.sha1}\n"
                f"SHA256: {self._job.analyzable.sha256}"
            )

        return observable

    def _create_alert(self, client) -> dict:
        """Create alert in TheHive and return response."""
        alert_data = {
            "type": self.alert_type,
            "source": self.alert_source,
            "sourceRef": str(self.job_id),
            "title": f"IntelOwl Analysis - {self.observable_value}",
            "description": self.description,
            "severity": self.severity,
            "tlp": self.tlp,
            "pap": self.pap,
            "tags": self.thehive_tags,
            "externalLink": self.external_link,
            "observables": [self._build_observable()],
        }

        try:
            alert = client.alert.create(alert=alert_data)
            return {"alert": alert, "mode": "alert"}
        except Exception as e:
            raise ConnectorRunException(f"Failed to create TheHive alert: {e}")

    def _create_case(self, client) -> dict:
        """Create case with observable in TheHive and return response."""
        case_data = {
            "title": f"IntelOwl Analysis - {self.observable_value}",
            "description": self.description,
            "severity": self.severity,
            "tlp": self.tlp,
            "pap": self.pap,
            "tags": self.thehive_tags,
        }

        # Add case template if specified
        if self.case_template:
            case_data["template"] = self.case_template

        try:
            # Create case
            case = client.case.create(case=case_data)
            case_id = case.get("_id") or case.get("id")

            # Add observable to case
            observable_data = self._build_observable()
            observable = client.case.create_observable(
                case_id=case_id, observable=observable_data
            )

            return {
                "case": case,
                "observable": observable,
                "mode": "case",
            }
        except Exception as e:
            raise ConnectorRunException(f"Failed to create TheHive case: {e}")

    def run(self) -> dict:
        """Main execution - creates alert or case in TheHive."""
        client = self._create_client()

        if self.mode == "alert":
            return self._create_alert(client)
        else:
            return self._create_case(client)

    @classmethod
    def _monkeypatch(cls):
        """Testing mocks for TheHive API calls."""

        class MockAlertEndpoint:
            """Mock alert endpoint for testing."""

            @staticmethod
            def create(alert: dict) -> dict:
                return {
                    "_id": "alert-mock-123",
                    "title": alert.get("title"),
                    "type": alert.get("type"),
                    "source": alert.get("source"),
                }

        class MockCaseEndpoint:
            """Mock case endpoint for testing."""

            @staticmethod
            def create(case: dict) -> dict:
                return {
                    "_id": "case-mock-456",
                    "title": case.get("title"),
                    "caseId": 1,
                }

            @staticmethod
            def create_observable(case_id: str, observable: dict) -> dict:
                return {
                    "_id": "obs-mock-789",
                    "dataType": observable.get("dataType"),
                    "data": observable.get("data"),
                }

        class MockTheHiveApi:
            """Mock TheHive API client for testing."""

            def __init__(self, *args, **kwargs):
                self.alert = MockAlertEndpoint()
                self.case = MockCaseEndpoint()

        patches = [
            if_mock_connections(
                patch(
                    "thehive4py.TheHiveApi",
                    side_effect=MockTheHiveApi,
                )
            )
        ]
        return super()._monkeypatch(patches=patches)
