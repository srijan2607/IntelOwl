// This file is a part of IntelOwl https://github.com/intelowlproject/IntelOwl
// See the file 'LICENSE' for copying permission.

import React, { useState } from "react";
import PropTypes from "prop-types";
import { Modal, ModalBody, ModalHeader } from "reactstrap";
import { VisualizerTooltip } from "../VisualizerTooltip";

export function ImageVisualizer({
  size,
  alignment,
  disable,
  id,
  url,
  base64,
  title,
  description,
  alt,
  maxWidth,
  maxHeight,
  isChild,
}) {
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [imageError, setImageError] = useState(false);

  // Determine image source
  const imageSrc = url || (base64 ? `data:image/png;base64,${base64}` : "");

  // Handle image load error
  const handleImageError = () => {
    setImageError(true);
  };

  // Toggle modal for full-size view
  const toggleModal = () => {
    if (!disable) {
      setIsModalOpen(!isModalOpen);
    }
  };

  // Render error state
  if (imageError || !imageSrc) {
    return (
      <div
        className={`${size} ${isChild ? "small" : ""} p-2 m-1 d-flex flex-column align-items-${alignment} justify-content-${alignment} ${disable ? "opacity-25" : ""}`}
        id={id}
      >
        <div className="text-muted border rounded p-3 text-center">
          <span className="text-danger">⚠️ Image failed to load</span>
          {title && <p className="mb-0 mt-2 small">{title}</p>}
        </div>
      </div>
    );
  }

  return (
    <>
      <div
        className={`${size} ${isChild ? "small" : ""} p-2 m-1 d-flex flex-column align-items-${alignment} justify-content-${alignment} ${disable ? "opacity-25" : ""}`}
        id={id}
      >
        {/* Title */}
        {title && (
          <p className={`mb-2 fw-bold ${isChild ? "small" : ""}`}>{title}</p>
        )}

        {/* Image Container */}
        <div
          className="image-container position-relative"
          style={{
            maxWidth,
            maxHeight,
            cursor: disable ? "default" : "zoom-in",
          }}
          onClick={toggleModal}
          onKeyDown={(e) => e.key === "Enter" && toggleModal()}
          role="button"
          tabIndex={disable ? -1 : 0}
          id={`${id}-tooltip`}
        >
          <img
            src={imageSrc}
            alt={alt || title || "Visualizer Image"}
            className="img-fluid rounded border"
            style={{
              maxWidth: "100%",
              maxHeight,
              objectFit: "contain",
            }}
            onError={handleImageError}
            loading="lazy"
          />

          {/* Zoom overlay hint */}
          {!disable && (
            <div
              className="position-absolute top-0 end-0 m-1 bg-dark bg-opacity-50 rounded px-1"
              style={{ fontSize: "0.7rem" }}
            >
              🔍 Click to enlarge
            </div>
          )}
        </div>

        {/* Description */}
        {description && (
          <p className={`mt-2 text-muted ${isChild ? "small" : ""}`}>
            {description}
          </p>
        )}
      </div>

      {/* Tooltip */}
      <VisualizerTooltip
        idElement={`${id}-tooltip`}
        copyText={url || ""}
        link={url || ""}
        disable={disable}
        description={description}
      />

      {/* Full-size Modal */}
      <Modal
        isOpen={isModalOpen}
        toggle={toggleModal}
        size="xl"
        centered
        className="visualizer-image-modal"
      >
        <ModalHeader toggle={toggleModal}>
          {title || "Image Preview"}
        </ModalHeader>
        <ModalBody className="text-center p-2">
          <img
            src={imageSrc}
            alt={alt || title || "Full size image"}
            className="img-fluid"
            style={{ maxHeight: "80vh" }}
          />
          {description && <p className="mt-3 text-muted">{description}</p>}
        </ModalBody>
      </Modal>
    </>
  );
}

ImageVisualizer.propTypes = {
  size: PropTypes.string.isRequired,
  id: PropTypes.string.isRequired,
  url: PropTypes.string,
  base64: PropTypes.string,
  title: PropTypes.string,
  description: PropTypes.string,
  alt: PropTypes.string,
  maxWidth: PropTypes.string,
  maxHeight: PropTypes.string,
  alignment: PropTypes.string,
  disable: PropTypes.bool,
  isChild: PropTypes.bool,
};

ImageVisualizer.defaultProps = {
  url: "",
  base64: "",
  title: "",
  description: "",
  alt: "",
  maxWidth: "100%",
  maxHeight: "400px",
  alignment: "center",
  disable: false,
  isChild: false,
};
