export type RenderMode = 'REMOTION_2_5D' | 'I2V_CLIP';

export interface ShotSpec {
  shot_id: string;
  act: string;
  render_mode: RenderMode;
  i2v_clip_id: string;
  start_time: string;
  end_time: string;
  start_sec: number;
  end_sec: number;
  duration_sec: number;
  start_frame: number;
  end_frame: number;
  duration_frames: number;
  lyric_or_music: string;
  bg_asset: string;
  fg_assets: string[];
  ui_overlays: string[];
  camera_motion_2_5d: string;
  fx_layer: string;
  transition_out: string;
  foley_cue: string;
  foley_db: number;
}

export interface TimelineData {
  project: string;
  song: string;
  fps: number;
  resolution: {
    width: number;
    height: number;
  };
  total_duration_sec: number;
  total_frames: number;
  total_shots: number;
  shots: ShotSpec[];
}

export interface UiOverlaySpec {
  ui_id: string;
  shot_id: string;
  time_range: string;
  component: string;
  target_surface: string;
  text_lines: string[];
  style_spec: string;
  animation: string;
}

export type FilmProps = {
  showLyrics: boolean;
  showDebugHud: boolean;
  enablePaperGrain: boolean;
};
