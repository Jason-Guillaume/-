import React from 'react';
import {
  AbsoluteFill,
  Audio,
  OffthreadVideo,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import { AUDIO_PUBLIC_PATH } from '../generated/mediaStatus';
import { CinemaStoryCard } from './CinemaStoryCards';
import {
  EDITORIAL_TIMELINE,
  FPS,
  LYRICS_5M13,
  TOTAL_FRAMES,
  type EditSegment,
  type MoodGrade,
} from './timeline3d';

const FONT_SERIF =
  '"Songti SC", "STSong", "Noto Serif CJK SC", "PingFang SC", Georgia, serif';
const FONT_SANS =
  '"PingFang SC", "Hiragino Sans GB", "Noto Sans SC", system-ui, sans-serif';

function getMoodFilter(mood: MoodGrade): string {
  switch (mood) {
    case 'midnight-rain':
      return 'contrast(1.05) saturate(0.95) brightness(0.97)';
    case 'warm-memory':
      return 'contrast(1.03) saturate(1.08) sepia(0.06) brightness(1.02)';
    case 'golden-sunset':
      return 'contrast(1.04) saturate(1.12) sepia(0.08) brightness(1.03)';
    case 'storm-cold':
      return 'contrast(1.06) saturate(0.84) brightness(0.93)';
    case 'cafe-ache':
      return 'contrast(1.05) saturate(0.90) brightness(0.96)';
    case 'resolute-night':
      return 'contrast(1.08) saturate(0.92) brightness(0.96)';
    case 'climax-rain':
      return 'contrast(1.07) saturate(1.02) brightness(0.99)';
    case 'mirror-flash':
      return 'contrast(1.04) saturate(1.18) sepia(0.18) brightness(1.07)';
    case 'spring-dawn':
      return 'contrast(1.03) saturate(1.08) brightness(1.04)';
  }
}

const CaptionCardLayer: React.FC<{
  card: NonNullable<EditSegment['captionCard']>;
  durationFrames: number;
}> = ({ card, durationFrames }) => {
  const frame = useCurrentFrame();
  const fadeIn = interpolate(frame, [0, 20], [0, 1], { extrapolateRight: 'clamp' });
  const fadeOut = interpolate(frame, [Math.max(22, durationFrames - 22), durationFrames], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const opacity = fadeIn * fadeOut;
  const lift = interpolate(frame, [0, 28], [14, 0], { extrapolateRight: 'clamp' });

  // 1. Opening & Ending main cinema title cards
  if (card.style === 'opening' || card.style === 'ending') {
    return (
      <AbsoluteFill
        style={{
          zIndex: 60,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: card.style === 'opening' ? 'flex-start' : 'center',
          paddingTop: card.style === 'opening' ? 120 : 0,
          opacity,
          pointerEvents: 'none',
        }}
      >
        <div
          style={{
            transform: `translateY(${lift}px)`,
            textAlign: 'center',
            padding: '32px 72px',
            borderRadius: 24,
            background:
              card.style === 'ending'
                ? 'radial-gradient(ellipse at center, rgba(16,24,38,0.50) 0%, rgba(16,24,38,0) 76%)'
                : 'radial-gradient(ellipse at center, rgba(10,16,28,0.54) 0%, rgba(10,16,28,0) 76%)',
          }}
        >
          {card.eyebrow && (
            <div
              style={{
                fontFamily: FONT_SANS,
                fontSize: 22,
                fontWeight: 400,
                letterSpacing: 5,
                paddingLeft: 5,
                color: '#FFE5AC',
                marginBottom: 16,
                textShadow: '0 2px 14px rgba(0,0,0,0.8)',
              }}
            >
              {card.eyebrow}
            </div>
          )}
          <div
            style={{
              fontFamily: FONT_SERIF,
              fontSize: card.style === 'ending' ? 88 : 78,
              fontWeight: 500,
              letterSpacing: 26,
              paddingLeft: 26,
              color: '#FFFDF7',
              textShadow: '0 6px 28px rgba(0,0,0,0.62), 0 0 20px rgba(255,222,160,0.32)',
            }}
          >
            {card.title}
          </div>
          <div
            style={{
              width: 120,
              height: 1.5,
              margin: '18px auto 16px',
              background: 'linear-gradient(90deg, transparent, rgba(255,228,176,0.9), transparent)',
            }}
          />
          {card.subtitle && (
            <div
              style={{
                fontFamily: FONT_SANS,
                fontSize: 25,
                fontWeight: 300,
                letterSpacing: 7,
                paddingLeft: 7,
                color: 'rgba(255, 245, 224, 0.94)',
                textShadow: '0 3px 16px rgba(0,0,0,0.72)',
              }}
            >
              {card.subtitle}
            </div>
          )}
          {card.footer && (
            <div
              style={{
                fontFamily: FONT_SERIF,
                fontSize: 22,
                fontWeight: 400,
                letterSpacing: 3.5,
                paddingLeft: 3.5,
                marginTop: 28,
                color: 'rgba(255, 244, 218, 0.88)',
                textShadow: '0 2px 14px rgba(0,0,0,0.8)',
              }}
            >
              {card.footer}
            </div>
          )}
        </div>
      </AbsoluteFill>
    );
  }

  // 2. Epilogue / Interlude lower-third cinema narration (strictly during lyric-free instrumental moments!)
  if (card.style === 'epilogue') {
    return (
      <AbsoluteFill
        style={{
          zIndex: 58,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'flex-end',
          paddingBottom: 78,
          opacity,
          pointerEvents: 'none',
        }}
      >
        <div
          style={{
            transform: `translateY(${lift * 0.6}px)`,
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            gap: 10,
            padding: '16px 42px',
            borderRadius: 18,
            background: 'rgba(12, 18, 30, 0.50)',
            backdropFilter: 'blur(12px)',
            border: '1px solid rgba(255, 240, 210, 0.22)',
            boxShadow: '0 14px 36px rgba(0, 0, 0, 0.34)',
          }}
        >
          {card.eyebrow && (
            <div
              style={{
                fontFamily: FONT_SANS,
                fontSize: 21,
                fontWeight: 500,
                letterSpacing: 6,
                paddingLeft: 6,
                color: '#FFE6AC',
                textShadow: '0 2px 10px rgba(0,0,0,0.65)',
              }}
            >
              {card.eyebrow}
            </div>
          )}
          <div
            style={{
              fontFamily: FONT_SERIF,
              fontSize: 33,
              fontWeight: 500,
              letterSpacing: 2.8,
              color: '#FFFDF9',
              textShadow: '0 3px 16px rgba(0,0,0,0.75)',
              textAlign: 'center',
            }}
          >
            {card.title}
          </div>
        </div>
      </AbsoluteFill>
    );
  }

  // 4. Handwritten warm parchment farewell note card (Act 7 keepsake box)
  return (
    <AbsoluteFill
      style={{
        zIndex: 56,
        display: 'flex',
        alignItems: 'flex-end',
        justifyContent: 'flex-end',
        padding: '0 96px 148px 0',
        opacity,
        pointerEvents: 'none',
      }}
    >
      <div
        style={{
          transform: `translateY(${lift}px) rotate(-1.4deg)`,
          background: 'linear-gradient(145deg, rgba(255,250,240,0.96), rgba(246,236,216,0.94))',
          border: '1.5px solid rgba(186,154,114,0.52)',
          borderRadius: 16,
          padding: '28px 42px',
          boxShadow: '0 22px 54px rgba(10,14,24,0.55)',
          maxWidth: 560,
        }}
      >
        <div
          style={{
            fontFamily: FONT_SERIF,
            fontSize: 33,
            fontWeight: 500,
            color: '#342820',
            letterSpacing: 2.6,
            lineHeight: 1.55,
          }}
        >
          {card.title}
        </div>
        {card.subtitle && (
          <div
            style={{
              fontFamily: FONT_SERIF,
              fontSize: 21,
              color: '#6E5847',
              textAlign: 'right',
              marginTop: 14,
              letterSpacing: 2,
            }}
          >
            {card.subtitle}
          </div>
        )}
      </div>
    </AbsoluteFill>
  );
};

const SegmentClip: React.FC<{ seg: EditSegment; hasSongAudio: boolean; isFirst: boolean }> = ({
  seg,
  hasSongAudio,
  isFirst,
}) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const fadeIn = seg.fadeInFrames ?? 12;

  // True cinema optical cross-dissolve: incoming shot fades cleanly 0 -> 1 ON TOP of the outgoing shot
  // which remains at opacity 1.0 underneath through the overlap tail — ZERO black dips on ANY cut!
  const segOpacity =
    fadeIn > 0
      ? interpolate(frame, [0, fadeIn], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })
      : 1;

  // Subtle theatrical 1.00 -> 1.032 continuous optical breathe, multiplied by any surgical cropScale (e.g. V07)
  const baseCrop = seg.cropScale ?? 1.0;
  const gentleScale = baseCrop * interpolate(frame, [0, durationInFrames], [1.0, 1.032]);
  const videoSrc = staticFile(`wan_3d_videos/${seg.videoId}.mp4`);
  const trimStartFrames = Math.round((seg.videoStartSec ?? 0) * fps);
  const ambientBaseVol = hasSongAudio ? 0 : 0.55;

  // Optional warm-gold or dawn-white cinema light-leak transition on Chorus Drops & Sunrise!
  const leakAlpha = seg.lightLeakIn
    ? interpolate(frame, [0, 8, 28], [0.0, 0.58, 0.0], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    : 0;

  return (
    <AbsoluteFill style={{ opacity: segOpacity, backgroundColor: isFirst ? '#070A10' : 'transparent' }}>
      <AbsoluteFill
        style={{
          transform: `scale(${gentleScale})`,
          transformOrigin: seg.cropOrigin ?? '50% 50%',
          filter: getMoodFilter(seg.mood),
        }}
      >
        <OffthreadVideo
          src={videoSrc}
          startFrom={trimStartFrames}
          playbackRate={seg.playbackRate ?? 1.0}
          muted={hasSongAudio}
          volume={
            hasSongAudio
              ? 0
              : (f) => {
                  const vIn = interpolate(f, [0, 15], [0, 1], { extrapolateRight: 'clamp' });
                  const vOut = interpolate(
                    f,
                    [Math.max(16, durationInFrames - 18), durationInFrames],
                    [1, 0],
                    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
                  );
                  return ambientBaseVol * vIn * vOut;
                }
          }
          style={{
            width: '100%',
            height: '100%',
            objectFit: 'cover',
          }}
        />
      </AbsoluteFill>

      {/* Mirror flashback subtle warm film glow + ultra-minimal year stamp (no narrator prose!) */}
      {(seg.mood === 'mirror-flash' || seg.memoryStamp) && (
        <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 50 }}>
          {seg.mood === 'mirror-flash' && (
            <AbsoluteFill
              style={{
                boxShadow: 'inset 0 0 130px rgba(255, 200, 120, 0.52)',
                border: '4px solid rgba(255, 224, 168, 0.34)',
              }}
            />
          )}
          {seg.memoryStamp && (
            <div
              style={{
                position: 'absolute',
                top: 44,
                ...(seg.memoryStampAlign === 'right' ? { right: 62 } : { left: 62 }),
                padding: '7px 20px',
                borderRadius: 999,
                background: 'rgba(14, 16, 22, 0.44)',
                backdropFilter: 'blur(10px)',
                border: '1px solid rgba(255, 240, 210, 0.30)',
              }}
            >
              <span
                style={{
                  fontFamily: FONT_SERIF,
                  fontSize: 23,
                  fontWeight: 500,
                  letterSpacing: 4,
                  paddingLeft: 4,
                  color: 'rgba(255, 248, 232, 0.92)',
                }}
              >
                {seg.memoryStamp}
              </span>
            </div>
          )}
        </AbsoluteFill>
      )}

      {/* Cinema Light Leak Transition */}
      {leakAlpha > 0.01 && (
        <AbsoluteFill
          style={{
            pointerEvents: 'none',
            opacity: leakAlpha,
            background:
              seg.lightLeakIn === 'dawn-white'
                ? 'radial-gradient(circle at 50% 45%, rgba(255,248,234,0.95) 0%, rgba(255,218,166,0.55) 45%, rgba(255,255,255,0) 85%)'
                : 'radial-gradient(circle at 38% 36%, rgba(255,210,132,0.9) 0%, rgba(255,152,72,0.45) 48%, rgba(0,0,0,0) 85%)',
            mixBlendMode: 'screen',
          }}
        />
      )}

      {/* Hero-Sized Dark-Glass Floating WeChat Narration Card */}
      {seg.storyCard && (
        <Sequence
          from={Math.round(seg.storyCard.offsetSec * fps)}
          durationInFrames={Math.max(1, Math.round(seg.storyCard.durationSec * fps))}
        >
          <CinemaStoryCard
            cardId={seg.storyCard.cardId}
            durationFrames={Math.max(1, Math.round(seg.storyCard.durationSec * fps))}
            placement={seg.storyCard.placement ?? 'top-right'}
          />
        </Sequence>
      )}

      {/* Primary Opening / Story Beat / Handwritten Note / Epilogue / Ending Card */}
      {seg.captionCard && (
        <Sequence
          from={Math.round(seg.captionCard.offsetSec * fps)}
          durationInFrames={Math.max(1, Math.round(seg.captionCard.durationSec * fps))}
        >
          <CaptionCardLayer
            card={seg.captionCard}
            durationFrames={Math.max(1, Math.round(seg.captionCard.durationSec * fps))}
          />
        </Sequence>
      )}

      {/* Optional Second Card in the Same Unbroken Shot (e.g., V21 Epilogue -> Final Title without jump-cut!) */}
      {seg.secondCaption && (
        <Sequence
          from={Math.round(seg.secondCaption.offsetSec * fps)}
          durationInFrames={Math.max(1, Math.round(seg.secondCaption.durationSec * fps))}
        >
          <CaptionCardLayer
            card={seg.secondCaption}
            durationFrames={Math.max(1, Math.round(seg.secondCaption.durationSec * fps))}
          />
        </Sequence>
      )}
    </AbsoluteFill>
  );
};

const SyncedCinemaLyrics: React.FC = () => {
  const frame = useCurrentFrame();
  const sec = frame / FPS;
  const active = LYRICS_5M13.find((l) => sec >= l.startSec && sec <= l.endSec);
  if (!active) return null;

  const localSec = sec - active.startSec;
  const totalSec = active.endSec - active.startSec;
  const fadeIn = interpolate(localSec, [0, 0.35], [0, 1], { extrapolateRight: 'clamp' });
  const fadeOut = interpolate(localSec, [Math.max(0.4, totalSec - 0.35), totalSec], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const rise = interpolate(localSec, [0, 0.35], [8, 0], { extrapolateRight: 'clamp' });

  return (
    <AbsoluteFill
      style={{
        zIndex: 70,
        pointerEvents: 'none',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'flex-end',
        alignItems: 'center',
        paddingBottom: 44,
      }}
    >
      <div
        style={{
          opacity: fadeIn * fadeOut,
          transform: `translateY(${rise}px)`,
          fontFamily: FONT_SANS,
          fontSize: active.emphasis ? 36 : 31,
          fontWeight: active.emphasis ? 500 : 400,
          letterSpacing: active.emphasis ? 3.5 : 2.2,
          color: active.emphasis ? '#FFF2D0' : '#FFFFFF',
          textShadow:
            '0 3px 16px rgba(0,0,0,0.88), 0 1px 4px rgba(0,0,0,0.95), 0 0 22px rgba(255,212,135,0.22)',
          padding: '8px 30px',
          borderRadius: 999,
          background: 'rgba(8, 12, 22, 0.28)',
          backdropFilter: 'blur(6px)',
          textAlign: 'center',
        }}
      >
        {active.text}
      </div>
    </AbsoluteFill>
  );
};

export type Cinema3DProps = {
  showLyrics?: boolean;
};

export const BestFriend3DCinema: React.FC<Cinema3DProps> = ({ showLyrics = true }) => {
  const frame = useCurrentFrame();
  const hasSongAudio = Boolean(AUDIO_PUBLIC_PATH);

  // Final silky fade to black in last 2 seconds (5:11.4 -> 5:13.4)
  const masterEndFade = interpolate(frame, [TOTAL_FRAMES - 60, TOTAL_FRAMES - 4], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill style={{ backgroundColor: '#05070C', overflow: 'hidden' }}>
      {/* Full-song 320kbps studio audio track */}
      {hasSongAudio && AUDIO_PUBLIC_PATH && (
        <Audio src={staticFile(AUDIO_PUBLIC_PATH)} volume={1.0} />
      )}

      {/* All 24 continuous beat-locked 3D cinema segments with true overlapping optical cross-dissolves */}
      {EDITORIAL_TIMELINE.map((seg, idx) => {
        const from = Math.round(seg.startSec * FPS);
        const nextSeg = EDITORIAL_TIMELINE[idx + 1];
        const nextFadeIn = nextSeg ? (nextSeg.fadeInFrames ?? 12) + 4 : 0;
        const durationInFrames = Math.min(
          TOTAL_FRAMES - from,
          Math.max(1, Math.round((seg.endSec - seg.startSec) * FPS) + nextFadeIn)
        );
        return (
          <Sequence key={seg.id} from={from} durationInFrames={durationInFrames}>
            <SegmentClip seg={seg} hasSongAudio={hasSongAudio} isFirst={idx === 0} />
          </Sequence>
        );
      })}

      {/* Subtle cinematic top/bottom vignette + bottom subtitle contrast scrim */}
      <AbsoluteFill
        style={{
          zIndex: 65,
          pointerEvents: 'none',
          background:
            'linear-gradient(180deg, rgba(6,10,18,0.24) 0%, rgba(6,10,18,0) 14%, rgba(6,10,18,0) 78%, rgba(6,10,18,0.52) 100%)',
        }}
      />

      {/* Exact millisecond-synced 《挚友》 5:13 Cinema Lyrics */}
      {showLyrics && <SyncedCinemaLyrics />}

      {/* Master closing fade to black */}
      {masterEndFade > 0.005 && (
        <AbsoluteFill
          style={{
            zIndex: 90,
            backgroundColor: '#000000',
            opacity: masterEndFade,
            pointerEvents: 'none',
          }}
        />
      )}
    </AbsoluteFill>
  );
};
