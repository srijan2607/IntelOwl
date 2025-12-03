// This file is a part of IntelOwl https://github.com/intelowlproject/IntelOwl
// See the file 'LICENSE' for copying permission.

import React from "react";
import "@testing-library/jest-dom";
import { render, screen, fireEvent } from "@testing-library/react";
import { ImageVisualizer } from "../../../../../../src/components/jobs/result/visualizer/elements/image";

describe("ImageVisualizer component", () => {
  test("renders image with URL", () => {
    render(
      <ImageVisualizer
        id="test-image"
        size="col-auto"
        url="https://example.com/test.png"
        title="Test Image"
        description="A test description"
      />,
    );

    const img = screen.getByRole("img");
    expect(img).toHaveAttribute("src", "https://example.com/test.png");
    expect(screen.getByText("Test Image")).toBeInTheDocument();
  });

  test("renders image with base64", () => {
    const base64 =
      "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==";
    render(
      <ImageVisualizer
        id="test-image-base64"
        size="col-auto"
        base64={base64}
        title="Base64 Image"
      />,
    );

    const img = screen.getByRole("img");
    expect(img).toHaveAttribute("src", `data:image/png;base64,${base64}`);
  });

  test("shows error state when image fails to load", () => {
    render(
      <ImageVisualizer
        id="test-image-error"
        size="col-auto"
        url="https://example.com/nonexistent.png"
        title="Broken Image"
      />,
    );

    const img = screen.getByRole("img");
    fireEvent.error(img);

    expect(screen.getByText(/Image failed to load/)).toBeInTheDocument();
  });

  test("opens modal on click when not disabled", () => {
    render(
      <ImageVisualizer
        id="test-image-modal"
        size="col-auto"
        url="https://example.com/test.png"
        title="Clickable Image"
      />,
    );

    const container = screen.getByRole("button");
    fireEvent.click(container);

    // Modal should be visible with title
    expect(screen.getByText("Clickable Image")).toBeInTheDocument();
  });

  test("applies disabled styling when disabled", () => {
    const { container } = render(
      <ImageVisualizer
        id="test-image-disabled"
        size="col-auto"
        url="https://example.com/test.png"
        title="Disabled Image"
        disable
      />,
    );

    // Should have opacity class
    const wrapper = container.querySelector("#test-image-disabled");
    expect(wrapper).toHaveClass("opacity-25");
  });

  test("renders with custom dimensions", () => {
    render(
      <ImageVisualizer
        id="test-image-custom"
        size="col-auto"
        url="https://example.com/test.png"
        maxWidth="500px"
        maxHeight="300px"
      />,
    );

    const container = screen.getByRole("button");
    expect(container).toHaveStyle({ maxWidth: "500px", maxHeight: "300px" });
  });

  test("uses alt text fallback correctly", () => {
    render(
      <ImageVisualizer
        id="test-image-alt"
        size="col-auto"
        url="https://example.com/test.png"
        description="Image description"
      />,
    );

    const img = screen.getByRole("img");
    expect(img).toHaveAttribute("alt", "Image description");
  });

  test("renders description when provided", () => {
    render(
      <ImageVisualizer
        id="test-image-desc"
        size="col-auto"
        url="https://example.com/test.png"
        description="This is a detailed description"
      />,
    );

    expect(
      screen.getByText("This is a detailed description"),
    ).toBeInTheDocument();
  });

  test("shows zoom hint when not disabled", () => {
    render(
      <ImageVisualizer
        id="test-image-zoom"
        size="col-auto"
        url="https://example.com/test.png"
      />,
    );

    expect(screen.getByText(/Click to enlarge/)).toBeInTheDocument();
  });
});
