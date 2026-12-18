import React from 'react';
import { Composition } from 'remotion';
import { BestFriendFilm } from './BestFriendFilm';
import { BestFriend3DCinema, type Cinema3DProps } from './cinema3d/BestFriend3DCinema';
import { FPS as FPS_3D, TOTAL_FRAMES as TOTAL_FRAMES_3D } from './cinema3d/timeline3d';
import { TIMELINE } from './data/assetMap';
import type { FilmProps } from './types';
import { BestFriendActingDemo } from './v2/BestFriendActingDemo';

const DEFAULT_PROPS: FilmProps = {
  showLyrics: true,
  showDebugHud: false,
  enablePaperGrain: true,
};

const DEFAULT_3D_PROPS: Cinema3DProps = {
  showLyrics: true,
};

export const RemotionRoot: React.FC = () => {
  return (
    <>
      {/* V3 Full 5:13 Eastern 3D Donghua Cinema Master (wan3.0-video + WeChat UI + LRC Sync, 1920x1080 @ 30fps) */}
      <Composition
        id="BestFriend3DCinema"
        component={BestFriend3DCinema}
        durationInFrames={TOTAL_FRAMES_3D}
        fps={FPS_3D}
        width={1920}
        height={1080}
        defaultProps={DEFAULT_3D_PROPS}
      />

      {/* V2 Articulated Full-Acting 45s Showcase (1920x1080 @ 30fps, 1350 frames) */}
      <Composition
        id="BestFriendActingDemo"
        component={BestFriendActingDemo}
        durationInFrames={1350}
        fps={30}
        width={1920}
        height={1080}
      />

      {/* V1 Full 5:13 Cinema Master (1920x1080 @ 30fps, 9390 frames) */}
      <Composition
        id="BestFriendFull"
        component={BestFriendFilm}
        durationInFrames={TIMELINE.total_frames}
        fps={TIMELINE.fps}
        width={1920}
        height={1080}
        defaultProps={DEFAULT_PROPS}
      />

      {/* 2. Fast 39s Intro + Verse 1 Preview (S01-S06, 0:00-0:39, 1170 frames) */}
      <Composition
        id="BestFriendPreview30s"
        component={BestFriendFilm}
        durationInFrames={1170}
        fps={TIMELINE.fps}
        width={1920}
        height={1080}
        defaultProps={{
          ...DEFAULT_PROPS,
          showDebugHud: true,
        }}
      />

      {/* 3. Social Vertical 9:16 Preview (1080x1920) */}
      <Composition
        id="BestFriendVertical"
        component={BestFriendFilm}
        durationInFrames={TIMELINE.total_frames}
        fps={TIMELINE.fps}
        width={1080}
        height={1920}
        defaultProps={DEFAULT_PROPS}
      />
    </>
  );
};
