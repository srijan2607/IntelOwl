from django.db import migrations
from django.db.models.fields.related_descriptors import (
    ForwardManyToOneDescriptor,
    ForwardOneToOneDescriptor,
    ManyToManyDescriptor,
)

plugin = {
    "name": "TheHive",
    "python_module": {
        "module": "thehive.TheHive",
        "base_path": "api_app.connectors_manager.connectors",
    },
    "description": "Export threat intelligence to TheHive platform. "
    "Creates alerts or cases with observables and links back to IntelOwl analysis. "
    "Supports TheHive 5.x via thehive4py library.",
    "disabled": False,
    "soft_time_limit": 30,
    "routing_key": "default",
    "health_check_status": True,
    "maximum_tlp": "RED",
    "run_on_failure": False,
    "health_check_task": None,
    "model": "connectors_manager.ConnectorConfig",
}

params = [
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "url_key_name",
        "type": "str",
        "description": "URL of your TheHive instance (e.g., https://thehive.example.com)",
        "is_secret": True,
        "required": True,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "api_key_name",
        "type": "str",
        "description": "API key for TheHive authentication",
        "is_secret": True,
        "required": True,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "ssl_verify",
        "type": "bool",
        "description": "Enable SSL certificate verification",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "mode",
        "type": "str",
        "description": "Creation mode: 'alert' creates an alert, 'case' creates a case",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "severity",
        "type": "int",
        "description": "Severity level: 1=Low, 2=Medium, 3=High, 4=Critical",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "tlp",
        "type": "int",
        "description": "TLP level: 0=CLEAR, 1=GREEN, 2=AMBER, 3=AMBER+STRICT, 4=RED",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "pap",
        "type": "int",
        "description": "PAP level: 0=CLEAR, 1=GREEN, 2=AMBER, 3=RED",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "tags",
        "type": "list",
        "description": "Additional tags to add to the alert/case",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "case_template",
        "type": "str",
        "description": "Case template name to use when mode is 'case'",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "alert_type",
        "type": "str",
        "description": "Alert type identifier",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "alert_source",
        "type": "str",
        "description": "Alert source identifier",
        "is_secret": False,
        "required": False,
    },
    {
        "python_module": {
            "module": "thehive.TheHive",
            "base_path": "api_app.connectors_manager.connectors",
        },
        "name": "include_analyzer_results",
        "type": "bool",
        "description": "Include analyzer execution summary in description",
        "is_secret": False,
        "required": False,
    },
]

values = [
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "ssl_verify",
            "type": "bool",
            "description": "Enable SSL certificate verification",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": True,
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "mode",
            "type": "str",
            "description": "Creation mode: 'alert' creates an alert, 'case' creates a case",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": "alert",
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "severity",
            "type": "int",
            "description": "Severity level: 1=Low, 2=Medium, 3=High, 4=Critical",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": 2,
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "tlp",
            "type": "int",
            "description": "TLP level: 0=CLEAR, 1=GREEN, 2=AMBER, 3=AMBER+STRICT, 4=RED",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": 2,
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "pap",
            "type": "int",
            "description": "PAP level: 0=CLEAR, 1=GREEN, 2=AMBER, 3=RED",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": 2,
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "tags",
            "type": "list",
            "description": "Additional tags to add to the alert/case",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": ["source:intelowl"],
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "case_template",
            "type": "str",
            "description": "Case template name to use when mode is 'case'",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": "",
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "alert_type",
            "type": "str",
            "description": "Alert type identifier",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": "IntelOwl",
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "alert_source",
            "type": "str",
            "description": "Alert source identifier",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": "IntelOwl",
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
    {
        "parameter": {
            "python_module": {
                "module": "thehive.TheHive",
                "base_path": "api_app.connectors_manager.connectors",
            },
            "name": "include_analyzer_results",
            "type": "bool",
            "description": "Include analyzer execution summary in description",
            "is_secret": False,
            "required": False,
        },
        "for_organization": False,
        "value": True,
        "updated_at": "2024-02-09T10:52:16.287639Z",
        "owner": None,
        "analyzer_config": None,
        "connector_config": "TheHive",
        "visualizer_config": None,
        "ingestor_config": None,
        "pivot_config": None,
    },
]


def _get_real_obj(Model, field, value):
    if (
        type(getattr(Model, field))
        in [ForwardManyToOneDescriptor, ForwardOneToOneDescriptor]
        and value
    ):
        other_model = getattr(Model, field).get_queryset().model
        # in case is a dictionary, we have to retrieve the object with every key
        if isinstance(value, dict):
            real_vals = {}
            for key, real_val in value.items():
                real_vals[key] = _get_real_obj(other_model, key, real_val)
            value = other_model.objects.get_or_create(**real_vals)[0]
        # it is just the primary key serialized
        else:
            value = other_model.objects.get(pk=value)
    return value


def _create_object(Model, data):
    mtm, no_mtm = {}, {}
    for field, value in data.items():
        if type(getattr(Model, field)) is ManyToManyDescriptor:
            mtm[field] = value
        else:
            value = _get_real_obj(Model, field, value)
            no_mtm[field] = value
    try:
        o = Model.objects.get(**no_mtm)
    except Model.DoesNotExist:
        o = Model(**no_mtm)
        o.full_clean()
        o.save()
        for field, value in mtm.items():
            attribute = getattr(o, field)
            attribute.set(value)
        return False
    return True


def migrate(apps, schema_editor):
    Parameter = apps.get_model("api_app", "Parameter")
    PluginConfig = apps.get_model("api_app", "PluginConfig")
    python_path = plugin.pop("model")
    Model = apps.get_model(*python_path.split("."))
    if not Model.objects.filter(name=plugin["name"]).exists():
        exists = _create_object(Model, plugin)
        if not exists:
            for param in params:
                _create_object(Parameter, param)
            for value in values:
                _create_object(PluginConfig, value)


def reverse_migrate(apps, schema_editor):
    python_path = plugin.pop("model")
    Model = apps.get_model(*python_path.split("."))
    Model.objects.get(name=plugin["name"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("api_app", "0001_2_initial_squashed"),
        ("connectors_manager", "0032_more_params_emails"),
    ]

    operations = [migrations.RunPython(migrate, reverse_migrate)]
    atomic = False
