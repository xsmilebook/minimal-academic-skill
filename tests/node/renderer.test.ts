import { describe, expect, it } from "vitest";
import fs from "node:fs";

import { containBox, validatePlanCapacity } from "../../scripts/pptx/render.js";

describe("renderer geometry", () => {
  it("contains wide images without distortion", () => {
    const box = containBox({ x: 0, y: 0, w: 10, h: 5 }, 1600, 900);
    expect(box.w).toBeCloseTo(8.8889, 3);
    expect(box.h).toBe(5);
  });

  it("rejects overlong titles", () => {
    expect(() =>
      validatePlanCapacity({
        slide_id: "s1",
        layout: "text-only",
        communicative_goal: "test",
        title_mode: "descriptive",
        title: "x".repeat(81),
        body: [],
        panels: [],
        notes: [],
        target_seconds: 30,
        citation_ids: [],
        status: "ready",
      }),
    ).toThrow(/title exceeds/);
  });

  it("rejects panels in text-only layouts", () => {
    expect(() =>
      validatePlanCapacity({
        slide_id: "s1",
        layout: "text-only",
        communicative_goal: "test",
        title_mode: "descriptive",
        title: "Text only",
        body: [],
        panels: [{ asset_id: "a1", alt_text: "forbidden" }],
        notes: [],
        target_seconds: 30,
        citation_ids: [],
        status: "ready",
      }),
    ).toThrow(/cannot contain panels/);
  });

  it("does not use PowerPoint drawing primitives", () => {
    const source = fs.readFileSync("scripts/pptx/render.ts", "utf8");
    expect(source).not.toContain(".addShape(");
    expect(source).not.toContain(".addChart(");
    expect(source).not.toContain(".addTable(");
  });
});
