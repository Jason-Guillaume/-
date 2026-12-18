import { staticFile } from 'remotion';
import timelineJson from '../generated/timeline.json';
import uiTextsJson from '../generated/ui_texts.json';
import type { TimelineData, UiOverlaySpec } from '../types';

export const TIMELINE: TimelineData = timelineJson as TimelineData;
export const UI_OVERLAYS: UiOverlaySpec[] = (uiTextsJson as { overlays: UiOverlaySpec[] }).overlays;

export const UI_BY_ID: Record<string, UiOverlaySpec> = Object.fromEntries(
  UI_OVERLAYS.map((u) => [u.ui_id, u])
);

const ASSET_FOLDER_BY_PREFIX: Record<string, string> = {
  REF: 'assets/01_refs',
  BG: 'assets/02_backgrounds',
  PRP: 'assets/03_props_png',
  CHR: 'assets/04_characters_png',
  KEY: 'assets/05_keyframes',
};

export function getAssetUrl(assetId: string): string {
  const prefix = assetId.split('_')[0];
  const folder = ASSET_FOLDER_BY_PREFIX[prefix] ?? 'assets';
  return staticFile(`${folder}/${assetId}.png`);
}

export function getClipUrl(clipId: string): string {
  return staticFile(`clips/${clipId}.mp4`);
}
