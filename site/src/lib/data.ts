import { readFileSync } from 'node:fs';
import path from 'node:path';

export type CategoryKey =
  | 'inflacao'
  | 'juros'
  | 'correcao_monetaria'
  | 'construcao_civil'
  | 'poupanca'
  | 'mercado_imobiliario'
  | 'trabalho';

export type IndicatorUnit = 'brl' | 'brl_millions' | 'index' | 'percent' | string;

export type Frequency = 'monthly' | 'daily';

export interface IndicatorLatest {
  reference_date: string;
  value: number;
  ytd: number | null;
  last_12m: number | null;
  last_24m?: number | null;
}

export interface NextRelease {
  date: string;
  source: 'official' | 'estimated';
}

export interface IndicatorSummary {
  code: string;
  slug: string;
  name: string;
  category: CategoryKey;
  unit?: IndicatorUnit;
  frequency: Frequency;
  latest: IndicatorLatest;
  last_collected_at: string | null;
  next_release: NextRelease | null;
}

export interface CategorySection {
  label: string;
  indicators: string[];
}

export interface IndicatorIndex {
  generated_at: string;
  categories: Record<CategoryKey, CategorySection>;
  indicators: IndicatorSummary[];
}

export interface IndicatorValue {
  reference_date: string;
  value: number;
  ytd: number | null;
  last_12m: number | null;
  last_24m: number | null;
  since_inception: number | null;
}

export interface WageStep {
  from: string;
  until: string;
  value: number;
  change_brl: number | null;
  change_pct: number | null;
}

export interface WageHighlights {
  monthly: number;
  daily: number;
  hourly: number;
  day_divisor: number;
  hour_divisor: number;
  previous_value: number | null;
  adjustment_brl: number | null;
  adjustment_pct: number | null;
}

interface IndicatorCharts {
  current_year: string;
  history: string;
}

export interface IndicatorDetail {
  code: string;
  slug: string;
  name: string;
  short_description: string;
  long_description: string;
  category: CategoryKey;
  unit: IndicatorUnit;
  frequency: Frequency;
  source: { name: string; url: string };
  meta: { title: string; description: string };
  latest: IndicatorLatest;
  values: IndicatorValue[];
  charts: IndicatorCharts;
  localized_charts?: { en?: IndicatorCharts };
  last_collected_at: string | null;
  next_release: NextRelease | null;
  last_built_at: string;
  steps?: WageStep[];
  highlights?: WageHighlights | null;
}

const DATA_DIR = path.resolve('./data');

function readJson<T>(file: string): T {
  return JSON.parse(readFileSync(path.join(DATA_DIR, file), 'utf-8')) as T;
}

export function loadIndex(): IndicatorIndex {
  return readJson<IndicatorIndex>('indicators.json');
}

export function loadDetail(slug: string): IndicatorDetail {
  return readJson<IndicatorDetail>(`${slug}.json`);
}

export type GroupMetric = 'last_12m' | 'last_24m' | 'value' | 'ytd' | 'since_inception';

export interface GroupIndicatorRef {
  code: string;
  slug: string;
  name: string;
  metric: GroupMetric | string;
  style: 'line' | 'step';
}

export interface GroupLatestEntry {
  reference_date: string;
  value: number;
  last_12m: number | null;
  ytd: number | null;
  last_24m: number | null;
  since_inception?: number | null;
}

export interface GroupLatest {
  reference_date: string | null;
  values: Record<string, GroupLatestEntry>;
}

export interface Group {
  slug: string;
  title: string;
  description: string;
  metric: GroupMetric | string;
  indicators: GroupIndicatorRef[];
  chart: string;
  localized_charts?: { en?: string };
  latest: GroupLatest;
}

export interface GroupsIndex {
  generated_at: string;
  groups: Group[];
}

export function loadGroups(): GroupsIndex {
  return readJson<GroupsIndex>('groups.json');
}

export interface CalendarEntry {
  code: string;
  slug: string;
  name: string;
  category: CategoryKey;
  frequency: Frequency;
  reference_date: string | null;
  last_collected_at: string | null;
  next_release: NextRelease;
}

export interface CalendarIndex {
  generated_at: string;
  calendar: CalendarEntry[];
}

export function loadCalendar(): CalendarIndex {
  return readJson<CalendarIndex>('calendar.json');
}
