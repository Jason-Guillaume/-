import React from 'react';
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame } from 'remotion';
import { TIMELINE } from './data/assetMap';
import { AUDIO_PUBLIC_PATH } from './generated/mediaStatus';
import type { FilmProps } from './types';
import { PaperGrainOverlay } from './components/AtmosphereLayer';
import { ShotScene } from './components/ShotScene';

const FONT_LYRIC =
  '"Songti SC", "STSong", "Noto Serif SC", "PingFang SC", serif';

export const BestFriendFilm: React.FC<FilmProps> = ({
  showLyrics,
  showDebugHud,
  enablePaperGrain,
}) => {
  const frame = useCurrentFrame();

  // Locate active shot for clean lyric caption display (only sung lines, skip pure instrumental notes)
  const activeShot = TIMELINE.shots.find(
    (s) => frame >= s.start_frame && frame < s.end_frame
  );
  const isInstrumental =
    !activeShot ||
    activeShot.lyric_or_music.startsWith('纯') ||
    activeShot.lyric_or_music.startsWith('钢琴') ||
    activeShot.lyric_or_music.startsWith('（');

  return (
    <AbsoluteFill style={{ background: '#0B0E14' }}>
      {/* Synced song audio track (auto-enabled once standard .mp3/.wav/.flac is placed in ../audio/) */}
      {AUDIO_PUBLIC_PATH && <Audio src={staticFile(AUDIO_PUBLIC_PATH)} volume={1} />}

      {/* 42-shot sequential timeline spanning 0:00 -> 5:13 (9390 frames @ 30fps) */}
      {TIMELINE.shots.map((shot) => (
        <Sequence
          key={shot.shot_id}
          from={shot.start_frame}
          durationInFrames={shot.duration_frames}
          name={`${shot.shot_id}_${shot.act}`}
        >
          <ShotScene shot={shot} showDebugHud={showDebugHud} />
        </Sequence>
      ))}

      {/* Optional delicate cinema lyric bar along bottom edge */}
      {showLyrics && activeShot && !isInstrumental && (
        <div
          style={{
            position: 'absolute',
            left: 0,
            right: 0,
            bottom: 34,
            zIndex: 82,
            display: 'flex',
            justifyContent: 'center',
            pointerEvents: 'none',
          }}
        >
          <div
            style={{
              padding: '8px 28px',
              borderRadius: 999,
              background: 'rgba(18, 22, 32, 0.42)',
              backdropFilter: 'blur(6px)',
              color: '#FFFDF7',
              fontFamily: FONT_LYRIC,
              fontSize: 28,
              letterSpacing: 3,
              textShadow: '0 2px 10px rgba(0,0,0,0.65)',
            }}
          >
            {activeShot.lyric_or_music}
          </div>
        </div>
      )}

      {/* Global fine cold-press watercolor paper grain & warm cinema vignette */}
      <PaperGrainOverlay enabled={enablePaperGrain} />
    </AbsoluteFill>
  );
};
