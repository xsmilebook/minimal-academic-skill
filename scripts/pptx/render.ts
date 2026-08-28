import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import PptxGenJS from "pptxgenjs";
import YAML from "yaml";

type Box = { x: number; y: number; w: number; h: number };
type LayoutElement = { id: string; kind: string; box: Box; allow_overlap?: boolean };
type Panel = { asset_id: string; alt_text: string; label?: string | null; caption?: string | null };
type SlidePlan = {
  slide_id: string;
  layout: "cover" | "single-figure" | "comparison" | "figure-text" | "text-only";
  communicative_goal: string;
  title_mode: "assertion" | "question" | "descriptive";
  title: string;
  assertion?: string | null;
  body: string[];
  panels: Panel[];
  science?: {
    comparison_task?: string | null;
    shared_scale?: boolean | null;
    sample_size?: string | null;
    uncertainty_definition?: string | null;
    units?: string | null;
  } | null;
  takeaway?: string | null;
  notes: string[];
  target_seconds: number;
  citation_ids: string[];
  status: "ready" | "needs-review" | "backup";
};
type DeckPlan = {
  schema_version: "1.0";
  job_id: string;
  scenario: "paper-presentation";
  language: string;
  audience: string;
  primary_message: string;
  slides: SlidePlan[];
};
type Asset = {
  asset_id: string;
  path: string;
  width_px?: number | null;
  height_px?: number | null;
};
type AssetsManifest = { assets: Asset[] };
type Citation = {
  citation_id: string;
  short_text: string;
  full_text: string;
  doi?: string | null;
  url?: string | null;
};
type Citations = { citations: Citation[] };
type Theme = {
  slide: { width_in: number; height_in: number; margin_x_in: number };
  colors: { background: string; text: string; muted: string; accent: string; divider: string; warning: string };
  fonts: {
    latin: string;
    cjk: string;
    title_pt: number;
    deck_title_pt: number;
    body_pt: number;
    body_min_pt: number;
    citation_pt: number;
    figure_label_pt: number;
  };
};

type CliArgs = Record<string, string>;

function parseArgs(argv: string[]): CliArgs {
  const args: CliArgs = {};
  for (let index = 0; index < argv.length; index += 2) {
    const key = argv[index];
    const value = argv[index + 1];
    if (!key?.startsWith("--") || value === undefined) {
      throw new Error(`Invalid argument sequence near ${key ?? "end"}`);
    }
    args[key.slice(2)] = value;
  }
  return args;
}

function readJson<T>(filePath: string): T {
  return JSON.parse(fs.readFileSync(filePath, "utf8")) as T;
}

export function containBox(container: Box, imageWidth: number, imageHeight: number): Box {
  const imageRatio = imageWidth / imageHeight;
  const containerRatio = container.w / container.h;
  if (imageRatio > containerRatio) {
    const height = container.w / imageRatio;
    return { x: container.x, y: container.y + (container.h - height) / 2, w: container.w, h: height };
  }
  const width = container.h * imageRatio;
  return { x: container.x + (container.w - width) / 2, y: container.y, w: width, h: container.h };
}

export function validatePlanCapacity(slide: SlidePlan): void {
  if (slide.title.length > 80) throw new Error(`${slide.slide_id}: title exceeds 80 characters`);
  if (slide.body.join("").length > 360) throw new Error(`${slide.slide_id}: body exceeds 360 characters`);
  if (slide.layout === "single-figure" && slide.panels.length !== 1) {
    throw new Error(`${slide.slide_id}: single-figure needs one panel`);
  }
  if (slide.layout === "comparison" && slide.panels.length !== 2) {
    throw new Error(`${slide.slide_id}: comparison needs two panels`);
  }
  if ((slide.layout === "cover" || slide.layout === "text-only") && slide.panels.length !== 0) {
    throw new Error(`${slide.slide_id}: ${slide.layout} cannot contain panels`);
  }
  if (slide.layout === "figure-text" && slide.panels.length > 1) {
    throw new Error(`${slide.slide_id}: figure-text accepts at most one panel`);
  }
}

function addElement(report: LayoutElement[], id: string, kind: string, box: Box, allowOverlap = false): void {
  report.push({ id, kind, box, allow_overlap: allowOverlap || undefined });
}

function addTitle(
  slide: PptxGenJS.Slide,
  plan: SlidePlan,
  theme: Theme,
  report: LayoutElement[],
): void {
  const box = { x: 0.72, y: 0.43, w: 11.86, h: 0.56 };
  slide.addText(plan.title, {
    ...box,
    fontFace: theme.fonts.cjk,
    fontSize: theme.fonts.title_pt,
    bold: plan.title_mode === "assertion",
    color: theme.colors.text,
    margin: 0,
    breakLine: false,
    fit: "shrink",
    valign: "middle",
  });
  addElement(report, `${plan.slide_id}-title`, "title", box);
}

function addBody(slide: PptxGenJS.Slide, plan: SlidePlan, theme: Theme, box: Box, report: LayoutElement[]): void {
  if (!plan.body.length) return;
  const text = plan.body.map((item) => `• ${item}`).join("\n");
  slide.addText(text, {
    ...box,
    fontFace: theme.fonts.cjk,
    fontSize: theme.fonts.body_pt,
    color: theme.colors.text,
    margin: 0.06,
    breakLine: false,
    valign: "middle",
    paraSpaceAfter: 10,
  });
  addElement(report, `${plan.slide_id}-body`, "body", box);
}

function addImagePanel(
  slide: PptxGenJS.Slide,
  panel: Panel,
  asset: Asset,
  theme: Theme,
  container: Box,
  id: string,
  report: LayoutElement[],
): void {
  const imagePath = path.resolve(process.env.MAS_WORKSPACE_ROOT || process.cwd(), asset.path);
  if (!fs.existsSync(imagePath)) throw new Error(`Asset file not found: ${asset.path}`);
  const imageBox = containBox(container, asset.width_px || 1600, asset.height_px || 900);
  slide.addImage({ path: imagePath, ...imageBox, altText: panel.alt_text });
  addElement(report, `${id}-image`, "image", imageBox);
  if (panel.label) {
    const labelBox = { x: container.x, y: container.y - 0.28, w: container.w, h: 0.24 };
    slide.addText(panel.label, {
      ...labelBox,
      fontFace: theme.fonts.cjk,
      fontSize: theme.fonts.figure_label_pt,
      bold: true,
      color: theme.colors.text,
      margin: 0,
    });
    addElement(report, `${id}-label`, "figure-label", labelBox);
  }
  if (panel.caption) {
    const captionBox = { x: container.x, y: container.y + container.h + 0.04, w: container.w, h: 0.24 };
    slide.addText(panel.caption, {
      ...captionBox,
      fontFace: theme.fonts.cjk,
      fontSize: theme.fonts.figure_label_pt,
      color: theme.colors.muted,
      margin: 0,
      fit: "shrink",
    });
    addElement(report, `${id}-caption`, "caption", captionBox);
  }
}

function addTakeaway(slide: PptxGenJS.Slide, plan: SlidePlan, theme: Theme, report: LayoutElement[]): void {
  if (!plan.takeaway) return;
  const box = { x: 0.72, y: 6.38, w: 11.89, h: 0.43 };
  slide.addText(plan.takeaway, {
    ...box,
    fontFace: theme.fonts.cjk,
    fontSize: 20,
    bold: true,
    color: theme.colors.accent,
    margin: 0,
    fit: "shrink",
    valign: "middle",
  });
  addElement(report, `${plan.slide_id}-takeaway`, "takeaway", box);
}

function addFooter(
  slide: PptxGenJS.Slide,
  plan: SlidePlan,
  citations: Map<string, Citation>,
  theme: Theme,
  slideNumber: number,
  report: LayoutElement[],
): void {
  const used = plan.citation_ids.map((id) => citations.get(id)).filter((item): item is Citation => Boolean(item));
  const citationBox = { x: 0.72, y: 7.08, w: 11.15, h: 0.2 };
  slide.addText(used.map((item) => item.short_text).join(" · "), {
    ...citationBox,
    fontFace: theme.fonts.cjk,
    fontSize: theme.fonts.citation_pt,
    color: theme.colors.muted,
    margin: 0,
    fit: "shrink",
  });
  addElement(report, `${plan.slide_id}-citation`, "citation", citationBox);
  const numberBox = { x: 12.02, y: 7.08, w: 0.58, h: 0.2 };
  slide.addText(String(slideNumber), {
    ...numberBox,
    fontFace: theme.fonts.latin,
    fontSize: theme.fonts.citation_pt,
    color: theme.colors.muted,
    align: "right",
    margin: 0,
  });
  addElement(report, `${plan.slide_id}-number`, "page-number", numberBox);
}

function addNotes(slide: PptxGenJS.Slide, plan: SlidePlan, citations: Map<string, Citation>): void {
  const sources = plan.citation_ids
    .map((id) => citations.get(id))
    .filter((item): item is Citation => Boolean(item))
    .map((item) => `- ${item.full_text}${item.url ? ` ${item.url}` : ""}`);
  const noteText = [
    ...plan.notes,
    ...(plan.science
      ? [
          "",
          "[Science]",
          `- Comparison task: ${plan.science.comparison_task ?? "not-applicable"}`,
          `- Shared scale: ${String(plan.science.shared_scale ?? "not-applicable")}`,
          `- Sample size: ${plan.science.sample_size ?? "not-applicable"}`,
          `- Uncertainty: ${plan.science.uncertainty_definition ?? "not-applicable"}`,
          `- Units: ${plan.science.units ?? "not-applicable"}`,
        ]
      : []),
    "",
    `[Timing] ${plan.target_seconds} seconds`,
    "",
    "[Sources]",
    ...(sources.length ? sources : ["- No external source on this slide."]),
  ].join("\n");
  slide.addNotes(noteText);
}

function addCover(
  slide: PptxGenJS.Slide,
  plan: SlidePlan,
  deck: DeckPlan,
  theme: Theme,
  report: LayoutElement[],
): void {
  const titleBox = { x: 0.86, y: 1.25, w: 11.6, h: 2.0 };
  slide.addText(plan.title, {
    ...titleBox,
    fontFace: theme.fonts.cjk,
    fontSize: theme.fonts.deck_title_pt,
    bold: true,
    color: theme.colors.text,
    margin: 0,
    fit: "shrink",
    valign: "middle",
  });
  addElement(report, `${plan.slide_id}-title`, "deck-title", titleBox);
  const messageBox = { x: 0.86, y: 3.72, w: 10.8, h: 1.1 };
  slide.addText(plan.body.join("\n") || deck.primary_message, {
    ...messageBox,
    fontFace: theme.fonts.cjk,
    fontSize: theme.fonts.body_pt,
    color: theme.colors.muted,
    margin: 0,
    fit: "shrink",
  });
  addElement(report, `${plan.slide_id}-message`, "subtitle", messageBox);
}

export async function buildPresentation(args: CliArgs): Promise<void> {
  const required = ["plan", "assets", "citations", "theme", "output", "layout-report", "workspace"];
  for (const key of required) if (!args[key]) throw new Error(`Missing --${key}`);
  process.env.MAS_WORKSPACE_ROOT = path.resolve(args.workspace);
  const deck = readJson<DeckPlan>(args.plan);
  const manifest = readJson<AssetsManifest>(args.assets);
  const citationSet = readJson<Citations>(args.citations);
  const theme = YAML.parse(fs.readFileSync(args.theme, "utf8")) as Theme;
  const selectedFont = deck.language === "en-US" ? theme.fonts.latin : theme.fonts.cjk;
  const renderTheme: Theme = { ...theme, fonts: { ...theme.fonts, cjk: selectedFont } };
  const assetMap = new Map(manifest.assets.map((asset) => [asset.asset_id, asset]));
  const citationMap = new Map(citationSet.citations.map((citation) => [citation.citation_id, citation]));
  const pptx = new PptxGenJS();
  pptx.layout = "LAYOUT_WIDE";
  pptx.author = "Minimal Academic Slides";
  pptx.subject = deck.primary_message;
  pptx.title = deck.slides[0]?.title || deck.job_id;
  pptx.company = "minimal-academic-slides";
  pptx.theme = {
    headFontFace: selectedFont,
    bodyFontFace: selectedFont,
  };
  const report = {
    schema_version: "1.0",
    slide_width: theme.slide.width_in,
    slide_height: theme.slide.height_in,
    slides: [] as { slide_id: string; elements: LayoutElement[] }[],
  };

  deck.slides.forEach((plan, index) => {
    validatePlanCapacity(plan);
    const slide = pptx.addSlide();
    slide.background = { color: theme.colors.background };
    const elements: LayoutElement[] = [];
    if (plan.layout === "cover") {
      addCover(slide, plan, deck, renderTheme, elements);
    } else {
      addTitle(slide, plan, renderTheme, elements);
      if (plan.layout === "single-figure") {
        const asset = assetMap.get(plan.panels[0].asset_id);
        if (!asset) throw new Error(`Unknown asset ${plan.panels[0].asset_id}`);
        addImagePanel(slide, plan.panels[0], asset, renderTheme, { x: 0.78, y: 1.4, w: 11.76, h: 4.72 }, `${plan.slide_id}-p1`, elements);
      } else if (plan.layout === "comparison") {
        const containers = [
          { x: 0.72, y: 1.56, w: 5.79, h: 4.48 },
          { x: 6.83, y: 1.56, w: 5.79, h: 4.48 },
        ];
        plan.panels.forEach((panel, panelIndex) => {
          const asset = assetMap.get(panel.asset_id);
          if (!asset) throw new Error(`Unknown asset ${panel.asset_id}`);
          addImagePanel(slide, panel, asset, renderTheme, containers[panelIndex], `${plan.slide_id}-p${panelIndex + 1}`, elements);
        });
      } else if (plan.layout === "figure-text") {
        if (plan.panels[0]) {
          const asset = assetMap.get(plan.panels[0].asset_id);
          if (!asset) throw new Error(`Unknown asset ${plan.panels[0].asset_id}`);
          addImagePanel(slide, plan.panels[0], asset, renderTheme, { x: 0.72, y: 1.4, w: 7.35, h: 4.72 }, `${plan.slide_id}-p1`, elements);
        }
        addBody(slide, plan, renderTheme, { x: 8.45, y: 1.4, w: 4.16, h: 4.72 }, elements);
      } else if (plan.layout === "text-only") {
        addBody(slide, plan, renderTheme, { x: 0.86, y: 1.55, w: 11.55, h: 4.65 }, elements);
      }
      addTakeaway(slide, plan, renderTheme, elements);
      addFooter(slide, plan, citationMap, renderTheme, index + 1, elements);
    }
    addNotes(slide, plan, citationMap);
    report.slides.push({ slide_id: plan.slide_id, elements });
  });

  fs.mkdirSync(path.dirname(args.output), { recursive: true });
  await pptx.writeFile({ fileName: args.output });
  fs.writeFileSync(args["layout-report"], `${JSON.stringify(report, null, 2)}\n`, "utf8");
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  buildPresentation(parseArgs(process.argv.slice(2))).catch((error: unknown) => {
    console.error(error instanceof Error ? error.stack : String(error));
    process.exitCode = 1;
  });
}
