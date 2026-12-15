import { NO_CITY } from "../constants";
import {
  feature_Feature,
  model_City,
  model_EditionShelfmark,
  model_EditionSubjectCategory,
  type model_EditionTitlePageStatus,
} from "@hub-api";

export type Mode = "texts" | "images";

export type FilterGroup =
  | "General"
  | "Elements"
  | "Title Page"
  | "Material"
  | "Diagrams"
  | "Subject Categories";

export type Range = {
  start: number;
  end: number;
};

export const MIN_YEAR = 1482;
export const MIN_YEAR_MS = 500;
export const MAX_YEAR = 1883;

export const FLOATING_CITY_ENTRY: Required<model_City> = {
  name: NO_CITY,
  longitude: -16,
  latitude: 42,
};

export type Item = {
  key: string;
  reprintOf?: string | null;
  year: string | null;
  yearFrom: number | null;
  yearTo: number | null;
  yearIsApproximate: boolean;
  materialType: string | null;
  cities: string[];
  languages: string[];
  editors: string[];
  publishers: string[];
  repository: string | null;
  tpImageName: string | null;
  titlePageStatus: model_EditionTitlePageStatus;
  shortTitle: string | null;
  title: string | null;
  titleEn: string | null;
  imprint: string | null;
  imprintEn: string | null;
  facsimiles: model_EditionShelfmark[];
  shelfmarkProperties: string[];
  type: string;
  format: number | null;
  elementsBooks: Range[];
  elementsBooksExpanded: number[];
  additionalContent: string[];
  volumesCount: number | null;
  notes: string | null;
  study_corpora: string[];
  diagramCropsAvailable: boolean | null;
  hasDiagrams: boolean | undefined;
  visualElementsTypes: string[];
  subjectCategories: model_EditionSubjectCategory[];
  subjectCategoryValues: string[];
};

export type RadioProps = {
  name: string;
  options: [string, string];
  value: boolean;
  onChange: (value: boolean) => void;
};

export type ItemProps = {
  item: Item;
  height: number;
  width: number;
  mode: Mode;
  featuresById: Record<string, feature_Feature> | null;
};

export const STUDY_CORPUSES: Record<string, string> = {
  dh: "DH Core",
  dotted_lines: "Dotted Lines (Experiment)",
  dotted_lines_26_additional_works: "Dotted Lines (2026, Additional Works)",
  dotted_lines_26_elements: "Dotted Lines (2026, Elements)",
  Angela_metadata: "Angela Metadata",
  origin_eip_csv: "Original EiP",
  axiomatics_16: "Axiomatics 16",
  tps_experiment: "Title Pages (Experiment)",
  tps_experiment_reviewed: "Title Pages (Experiment, Reviewed)",
  tp_nov_26_elements: "Title Pages (November 2026, Elements)",
  tp_nov_26_other: "Title Pages (November 2026, Other Mathematics)",
  requires_facsimile_lookup: "Requires Facsimile Lookup",
};
