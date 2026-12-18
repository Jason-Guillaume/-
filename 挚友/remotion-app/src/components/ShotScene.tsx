import React from 'react';
import {
  AbsoluteFill,
  Img,
  OffthreadVideo,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import { getAssetUrl, getClipUrl } from '../data/assetMap';
import { AVAILABLE_CLIPS } from '../generated/mediaStatus';
import type { ShotSpec } from '../types';
import {
  DawnDustOverlay,
  GinkgoOverlay,
  HeadlightSweepOverlay,
  LampClickHaloOverlay,
  RainOverlay,
  SnowOverlay,
  SteamOverlay,
} from './AtmosphereLayer';
import { PropAndTitleOverlay } from './PropAndTitleOverlays';
import { WeChatUiOverlay } from './WeChatUI';

const WECHAT_UI_IDS = new Set([
  'UI_03',
  'UI_04',
  'UI_05',
  'UI_06',
  'UI_07',
  'UI_14',
  'UI_15',
  'UI_17',
  'UI_18',
  'UI_19',
  'UI_20',
  'UI_22',
  'UI_25',
]);

const FullFrameImage: React.FC<{
  assetId: string;
  scale?: number;
  translateX?: number;
  translateY?: number;
  opacity?: number;
  filter?: string;
  objectPosition?: string;
}> = ({
  assetId,
  scale = 1,
  translateX = 0,
  translateY = 0,
  opacity = 1,
  filter,
  objectPosition = 'center center',
}) => (
  <AbsoluteFill style={{ overflow: 'hidden', opacity }}>
    <Img
      src={getAssetUrl(assetId)}
      style={{
        width: '100%',
        height: '100%',
        objectFit: 'cover',
        objectPosition,
        transform: `translate(${translateX}px, ${translateY}px) scale(${scale})`,
        filter,
      }}
    />
  </AbsoluteFill>
);

export const ShotScene: React.FC<{
  shot: ShotSpec;
  showDebugHud?: boolean;
}> = ({ shot, showDebugHud = false }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const dur = shot.duration_frames;
  const sid = shot.shot_id;

  // Soft shot-level entry fade for seamless emotional flow (skip hard cuts)
  const hardCutShots = new Set(['S03', 'S06', 'S10', 'S26', 'S29', 'S33', 'S37']);
  const fadeInOp = hardCutShots.has(sid)
    ? 1
    : interpolate(frame, [0, 8], [0, 1], { extrapolateRight: 'clamp' });

  const hasLiveClip =
    shot.render_mode === 'I2V_CLIP' && Boolean(AVAILABLE_CLIPS[shot.i2v_clip_id]);

  // -------------------------------------------------------------------------
  // RENDER VISUAL BASE LAYER (I2V MP4 OR BESPOKE 2.5D CHOREOGRAPHY)
  // -------------------------------------------------------------------------
  const renderVisualLayer = (): React.ReactNode => {
    // 1. Live I2V MP4 video clip when present in ../clips/CLIP_XX.mp4
    if (hasLiveClip) {
      return (
        <AbsoluteFill style={{ overflow: 'hidden' }}>
          <OffthreadVideo
            src={getClipUrl(shot.i2v_clip_id)}
            style={{ width: '100%', height: '100%', objectFit: 'cover' }}
            muted
          />
          {sid === 'S38' && frame >= 120 && frame <= 135 && (
            <FullFrameImage assetId="KEY_02" scale={1.06} opacity={0.94} />
          )}
        </AbsoluteFill>
      );
    }

    // 2. I2V Shot Animatic Preview (before user drops CLIP_XX.mp4)
    if (shot.render_mode === 'I2V_CLIP') {
      const startAsset = shot.bg_asset;
      const endAsset = shot.fg_assets[0];
      const slowScale = interpolate(frame, [0, dur], [1.0, 1.07]);
      const slowPanX =
        sid === 'S10' || sid === 'S33'
          ? interpolate(frame, [0, dur], [-24, 24])
          : 0;

      // Special 4 Start->End Keyframe pairs: S25, S28, S35, S41
      if (endAsset) {
        // S41 snaps streetlight OFF right at frame 120 (4:54)!
        const morphStart = sid === 'S41' ? 118 : Math.floor(dur * 0.36);
        const morphEnd = sid === 'S41' ? 126 : Math.floor(dur * 0.64);
        const endOp = interpolate(frame, [morphStart, morphEnd], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const tiltY =
          sid === 'S41'
            ? interpolate(frame, [130, dur], [0, 62], {
                extrapolateLeft: 'clamp',
                extrapolateRight: 'clamp',
              })
            : 0;

        return (
          <AbsoluteFill>
            <FullFrameImage
              assetId={startAsset}
              scale={sid === 'S41' ? interpolate(frame, [0, dur], [1.14, 1.2]) : slowScale}
              translateY={tiltY}
            />
            <FullFrameImage
              assetId={endAsset}
              scale={sid === 'S41' ? interpolate(frame, [0, dur], [1.14, 1.2]) : slowScale}
              translateY={tiltY}
              opacity={endOp}
            />
            {sid === 'S25' && <HeadlightSweepOverlay startFrame={55} duration={85} />}
            {sid === 'S28' && <HeadlightSweepOverlay startFrame={20} duration={95} />}
            {sid === 'S41' && <LampClickHaloOverlay clickFrame={120} />}
          </AbsoluteFill>
        );
      }

      // Single-start-frame I2V shots with matching atmospheric motion
      return (
        <AbsoluteFill>
          <FullFrameImage assetId={startAsset} scale={slowScale} translateX={slowPanX} />
          {sid === 'S04' && <RainOverlay intensity="light" />}
          {sid === 'S10' && <GinkgoOverlay count={22} />}
          {sid === 'S11' && <SteamOverlay x={920} y={650} />}
          {sid === 'S12' && <SnowOverlay count={52} />}
          {(sid === 'S14' || sid === 'S33') && <RainOverlay intensity="heavy" />}
          {(sid === 'S18' || sid === 'S19' || sid === 'S20') && <RainOverlay intensity="medium" />}
          {sid === 'S40' && <DawnDustOverlay count={38} />}
          {/* S38 0.5s (15-frame) golden rooftop memory flash at 4:19 (frame 120..135) */}
          {sid === 'S38' && frame >= 120 && frame <= 135 && (
            <FullFrameImage assetId="KEY_02" scale={1.06} opacity={0.95} />
          )}
        </AbsoluteFill>
      );
    }

    // 3. Bespoke REMOTION_2_5D Choreographed Multi-Layer Shots
    switch (sid) {
      case 'S01': {
        const s = interpolate(frame, [0, dur], [1.0, 1.1]);
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_01" scale={s} />
            <RainOverlay intensity="medium" />
          </AbsoluteFill>
        );
      }

      case 'S02': {
        const panX = interpolate(frame, [0, dur], [-30, 20]);
        const charmRot = Math.sin(frame * 0.08) * 5;
        const phoneFlash = interpolate(frame, [dur - 14, dur], [0, 0.35], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_12" scale={1.06} translateX={panX} />
            <Img
              src={getAssetUrl('PRP_01')}
              style={{
                position: 'absolute',
                left: 280 + panX,
                top: 290,
                width: 420,
                height: 420,
                objectFit: 'contain',
              }}
            />
            <Img
              src={getAssetUrl('PRP_02')}
              style={{
                position: 'absolute',
                left: 720 + panX,
                top: 250,
                width: 580,
                height: 580,
                objectFit: 'contain',
              }}
            />
            <Img
              src={getAssetUrl('PRP_07')}
              style={{
                position: 'absolute',
                right: 170 - panX,
                top: 150,
                width: 300,
                height: 300,
                objectFit: 'contain',
                transformOrigin: 'top center',
                transform: `rotate(${charmRot}deg)`,
              }}
            />
            <AbsoluteFill
              style={{
                background: 'radial-gradient(circle at 80% 80%, rgba(190,220,255,0.85), transparent 60%)',
                opacity: phoneFlash,
              }}
            />
          </AbsoluteFill>
        );
      }

      case 'S03':
      case 'S05':
      case 'S06':
      case 'S08':
      case 'S17': {
        return (
          <AbsoluteFill>
            <FullFrameImage
              assetId="BG_12"
              scale={1.08}
              filter="blur(8px) brightness(0.55) saturate(0.8)"
            />
          </AbsoluteFill>
        );
      }

      case 'S07': {
        // UI_06 dissolves away after frame 130 revealing quiet Lin Yu beside rainy window
        const charOp = interpolate(frame, [115, 165], [0.25, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const breatheY = Math.sin(frame * 0.06) * 4;
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_01" scale={1.05} />
            <Img
              src={getAssetUrl('CHR_01')}
              style={{
                position: 'absolute',
                left: 560,
                bottom: -30 + breatheY,
                width: 820,
                height: 820,
                objectFit: 'contain',
                opacity: charOp,
              }}
            />
            <RainOverlay intensity="light" />
          </AbsoluteFill>
        );
      }

      case 'S09': {
        // Journal opens -> golden glow -> ginkgo leaf burst into memories!
        const openProg = interpolate(frame, [70, 140], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const goldGlow = interpolate(frame, [120, dur - 10], [0, 0.85], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const burstProg = interpolate(frame, [dur - 55, dur], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const zoom = interpolate(frame, [0, dur], [1.0, 1.12]);
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_12" scale={zoom} />
            <Img
              src={getAssetUrl('PRP_02')}
              style={{
                position: 'absolute',
                left: 580,
                top: 180,
                width: 760,
                height: 760,
                objectFit: 'contain',
                opacity: 1 - openProg,
                transform: `scale(${zoom})`,
              }}
            />
            <Img
              src={getAssetUrl('PRP_03')}
              style={{
                position: 'absolute',
                left: 410,
                top: 110,
                width: 1100,
                height: 860,
                objectFit: 'contain',
                opacity: openProg,
                transform: `scale(${0.92 + openProg * 0.14})`,
              }}
            />
            <AbsoluteFill
              style={{
                background:
                  'radial-gradient(circle at center, rgba(255,234,175,0.92) 0%, rgba(251,210,120,0.28) 65%, transparent 100%)',
                opacity: goldGlow,
                mixBlendMode: 'screen',
              }}
            />
            {burstProg > 0 && <GinkgoOverlay count={48} burstProgress={burstProg} />}
          </AbsoluteFill>
        );
      }

      case 'S13': {
        const s = interpolate(frame, [0, dur], [1.0, 1.06]);
        return <FullFrameImage assetId="KEY_05" scale={s} />;
      }

      case 'S15': {
        // Bus-stop farewell: Su Qing jogs cheerfully away rightward, journal flips to blank 2025.09 page
        const suqingX = interpolate(frame, [0, 120], [920, 1460], { extrapolateRight: 'clamp' });
        const suqingScale = interpolate(frame, [0, 120], [0.95, 0.62], { extrapolateRight: 'clamp' });
        const bob = Math.abs(Math.sin(frame * 0.22)) * 12;
        const pageOp = interpolate(frame, [105, 138], [0, 0.96], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_05" scale={interpolate(frame, [0, dur], [1.06, 1.0])} />
            <Img
              src={getAssetUrl('CHR_02')}
              style={{
                position: 'absolute',
                left: 420,
                bottom: 20,
                height: 760,
                objectFit: 'contain',
              }}
            />
            <Img
              src={getAssetUrl('CHR_11')}
              style={{
                position: 'absolute',
                left: suqingX,
                bottom: 80 + bob,
                height: 680 * suqingScale,
                objectFit: 'contain',
              }}
            />
            <SnowOverlay count={34} />
            {pageOp > 0.01 && (
              <AbsoluteFill
                style={{
                  background: `rgba(247, 241, 230, ${pageOp * 0.85})`,
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                }}
              >
                <Img
                  src={getAssetUrl('PRP_03')}
                  style={{ width: 1240, height: 920, objectFit: 'contain', opacity: pageOp }}
                />
              </AbsoluteFill>
            )}
          </AbsoluteFill>
        );
      }

      case 'S16': {
        // Warm memory drains to cool slate-blue autumn night + subtle lamp flicker
        const sat = interpolate(frame, [0, dur], [1.05, 0.72]);
        const flicker = frame >= 132 && frame <= 136 ? 0.82 : 1;
        return (
          <AbsoluteFill style={{ filter: `saturate(${sat}) brightness(${flicker})` }}>
            <FullFrameImage assetId="BG_06" scale={interpolate(frame, [0, dur], [1.04, 1.0])} />
            <Img
              src={getAssetUrl('CHR_02')}
              style={{
                position: 'absolute',
                left: 380,
                bottom: 10,
                height: 780,
                objectFit: 'contain',
              }}
            />
            <RainOverlay intensity="light" />
          </AbsoluteFill>
        );
      }

      case 'S21': {
        // Desk focus on neatly folded star umbrella behind Gu Chuan's frosted messages
        const s = interpolate(frame, [0, dur], [1.0, 1.06]);
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_09" scale={s} filter="blur(3px) brightness(0.78)" />
            <Img
              src={getAssetUrl('PRP_05')}
              style={{
                position: 'absolute',
                left: 560,
                bottom: 50,
                width: 820,
                height: 460,
                objectFit: 'contain',
                opacity: 0.92,
              }}
            />
            <RainOverlay intensity="light" />
          </AbsoluteFill>
        );
      }

      case 'S22': {
        const s = interpolate(frame, [0, dur], [1.0, 1.07]);
        return <FullFrameImage assetId="KEY_10" scale={s} />;
      }

      case 'S23': {
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_09" scale={1.03} />
            <Img
              src={getAssetUrl('CHR_04')}
              style={{
                position: 'absolute',
                left: 250,
                bottom: -20,
                height: 780,
                objectFit: 'contain',
              }}
            />
            <RainOverlay intensity="light" />
          </AbsoluteFill>
        );
      }

      case 'S24': {
        // Rain-glass separation: Lin Yu dim inside left vs Su Qing & Gu Chuan warmly sheltered outside right
        const push = interpolate(frame, [0, dur], [1.0, 1.06]);
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_09" scale={push} />
            <Img
              src={getAssetUrl('CHR_13')}
              style={{
                position: 'absolute',
                right: 260,
                bottom: 150,
                height: 640,
                objectFit: 'contain',
                opacity: 0.88,
                filter: 'blur(0.8px) brightness(1.06)',
              }}
            />
            <Img
              src={getAssetUrl('CHR_04')}
              style={{
                position: 'absolute',
                left: 130,
                bottom: -40,
                height: 740,
                objectFit: 'contain',
                filter: 'brightness(0.84) saturate(0.85)',
              }}
            />
            <RainOverlay intensity="medium" />
          </AbsoluteFill>
        );
      }

      case 'S26': {
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_09" scale={1.06} filter="blur(8px) brightness(0.62)" />
          </AbsoluteFill>
        );
      }

      case 'S27': {
        // Rain-blurred subjective POV outside window using KEY_11B zoomed gently
        const s = interpolate(frame, [0, dur], [1.04, 1.12]);
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="KEY_11B" scale={s} filter="saturate(0.9)" />
            <RainOverlay intensity="medium" />
          </AbsoluteFill>
        );
      }

      case 'S29': {
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_13" scale={1.04} filter="blur(4px) brightness(1.04)" />
          </AbsoluteFill>
        );
      }

      case 'S30': {
        // Beat-synced 3-step packing drop into open kraft box!
        const drop1 = spring({ frame: Math.max(0, frame - 10), fps, config: { damping: 14 } });
        const drop2 = spring({ frame: Math.max(0, frame - 44), fps, config: { damping: 14 } });
        const drop3 = spring({ frame: Math.max(0, frame - 78), fps, config: { damping: 14 } });
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_13" scale={1.03} />
            <Img
              src={getAssetUrl('PRP_11')}
              style={{
                position: 'absolute',
                left: 510,
                top: 90,
                width: 900,
                height: 900,
                objectFit: 'contain',
              }}
            />
            {frame >= 10 && (
              <Img
                src={getAssetUrl('PRP_02')}
                style={{
                  position: 'absolute',
                  left: 720,
                  top: 320,
                  width: 440,
                  height: 440,
                  objectFit: 'contain',
                  transform: `translateY(${(1 - drop1) * -280}px) scale(${1.18 - drop1 * 0.24}) rotate(-4deg)`,
                  opacity: drop1,
                }}
              />
            )}
            {frame >= 44 && (
              <Img
                src={getAssetUrl('PRP_07')}
                style={{
                  position: 'absolute',
                  left: 880,
                  top: 390,
                  width: 240,
                  height: 240,
                  objectFit: 'contain',
                  transform: `translateY(${(1 - drop2) * -260}px) scale(${1.15 - drop2 * 0.2}) rotate(14deg)`,
                  opacity: drop2,
                }}
              />
            )}
            {frame >= 78 && (
              <Img
                src={getAssetUrl('PRP_13')}
                style={{
                  position: 'absolute',
                  left: 740,
                  top: 370,
                  width: 420,
                  height: 300,
                  objectFit: 'contain',
                  transform: `translateY(${(1 - drop3) * -260}px) scale(${1.15 - drop3 * 0.2}) rotate(6deg)`,
                  opacity: drop3,
                }}
              />
            )}
          </AbsoluteFill>
        );
      }

      case 'S31': {
        // Sealed box lifting cleanly toward bright bedroom upper shelf
        const liftY = interpolate(frame, [78, dur], [0, -160], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const bgBlend = interpolate(frame, [75, 105], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_13" scale={1.03} />
            <FullFrameImage assetId="BG_02" scale={1.04} opacity={bgBlend} />
            <Img
              src={getAssetUrl('PRP_12')}
              style={{
                position: 'absolute',
                left: 610,
                top: 230 + liftY,
                width: 700,
                height: 700,
                objectFit: 'contain',
                transform: `scale(${interpolate(frame, [78, dur], [1, 0.72], {
                  extrapolateLeft: 'clamp',
                  extrapolateRight: 'clamp',
                })})`,
              }}
            />
          </AbsoluteFill>
        );
      }

      case 'S34': {
        // Mirror callback to S11: blank hot cup outside store + 16% ghost reflection of golden KEY_03
        const pan = interpolate(frame, [0, dur], [-20, 20]);
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_09" scale={1.06} translateX={pan} />
            <FullFrameImage
              assetId="KEY_03"
              scale={1.04}
              translateX={pan * 0.5}
              opacity={0.18}
              filter="sepia(0.25) blur(1px)"
            />
            <Img
              src={getAssetUrl('PRP_10')}
              style={{
                position: 'absolute',
                left: 780 + pan,
                bottom: 120,
                width: 340,
                height: 340,
                objectFit: 'contain',
              }}
            />
            <RainOverlay intensity="light" />
          </AbsoluteFill>
        );
      }

      case 'S36': {
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_06" scale={1.05} filter="blur(7px) brightness(0.62)" />
          </AbsoluteFill>
        );
      }

      case 'S37': {
        // High-angle crosswalk divergence: Couple walks upper-right, Lin Yu walks steadily lower-left
        const zoomOut = interpolate(frame, [0, dur], [1.14, 1.0]);
        const coupleX = interpolate(frame, [0, dur], [1040, 1410]);
        const coupleY = interpolate(frame, [0, dur], [260, 190]);
        const linyuX = interpolate(frame, [0, dur], [660, 360]);
        const linyuY = interpolate(frame, [0, dur], [300, 390]);
        const stepBob = Math.abs(Math.sin(frame * 0.16)) * 7;
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_14" scale={zoomOut} />
            <Img
              src={getAssetUrl('CHR_13')}
              style={{
                position: 'absolute',
                left: coupleX,
                top: coupleY - stepBob * 0.5,
                height: 540,
                objectFit: 'contain',
                opacity: 0.94,
              }}
            />
            <Img
              src={getAssetUrl('CHR_08')}
              style={{
                position: 'absolute',
                left: linyuX,
                top: linyuY - stepBob,
                height: 620,
                objectFit: 'contain',
              }}
            />
          </AbsoluteFill>
        );
      }

      case 'S39': {
        // Locked-camera 3-season cross-dissolve: Autumn rain (BG_01) -> Winter frost (BG_03) -> Spring dawn (BG_04)!
        const winterOp = interpolate(frame, [80, 150], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const springOp = interpolate(frame, [195, 275], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const zoom = interpolate(frame, [0, dur], [1.0, 1.04]);
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_01" scale={zoom} />
            <FullFrameImage assetId="BG_03" scale={zoom} opacity={winterOp} />
            <FullFrameImage assetId="BG_04" scale={zoom} opacity={springOp} />
            {springOp > 0.3 && <DawnDustOverlay count={36} />}
          </AbsoluteFill>
        );
      }

      case 'S42': {
        // Wide sunlit spring morning avenue: Lin Yu walks lightly into sunrise, camera gently rises
        const liftY = interpolate(frame, [0, dur], [-28, 42]);
        const scaleBg = interpolate(frame, [0, dur], [1.14, 1.1]);
        const walkerScale = interpolate(frame, [0, dur], [0.95, 0.62]);
        const walkerY = interpolate(frame, [0, dur], [440, 520]);
        const bob = Math.abs(Math.sin(frame * 0.17)) * 8;
        return (
          <AbsoluteFill>
            <FullFrameImage assetId="BG_15" scale={scaleBg} translateY={liftY} />
            <Img
              src={getAssetUrl('CHR_14')}
              style={{
                position: 'absolute',
                left: '50%',
                top: walkerY - bob,
                height: 640 * walkerScale,
                objectFit: 'contain',
                transform: 'translateX(-50%)',
              }}
            />
            <DawnDustOverlay count={48} />
          </AbsoluteFill>
        );
      }

      default:
        return (
          <FullFrameImage
            assetId={shot.bg_asset}
            scale={interpolate(frame, [0, dur], [1.0, 1.06])}
          />
        );
    }
  };

  return (
    <AbsoluteFill style={{ background: '#111620', opacity: fadeInOp }}>
      {renderVisualLayer()}

      {/* Code-rendered UI & Prop Overlays */}
      {shot.ui_overlays.map((uiId) =>
        WECHAT_UI_IDS.has(uiId) ? (
          <WeChatUiOverlay key={uiId} uiId={uiId} durationFrames={dur} />
        ) : (
          <PropAndTitleOverlay key={uiId} uiId={uiId} durationFrames={dur} />
        )
      )}

      {/* Optional subtle Director Debug HUD (off by default for clean exports) */}
      {showDebugHud && (
        <div
          style={{
            position: 'absolute',
            left: 24,
            top: 20,
            zIndex: 99,
            padding: '6px 14px',
            borderRadius: 8,
            background: 'rgba(12, 18, 28, 0.72)',
            color: '#F4ECE1',
            fontSize: 16,
            fontFamily: 'monospace',
          }}
        >
          {shot.shot_id} · {shot.act} ·{' '}
          {shot.render_mode === 'I2V_CLIP'
            ? hasLiveClip
              ? `I2V LIVE (${shot.i2v_clip_id}.mp4)`
              : `I2V 预览占位 (待放入 ${shot.i2v_clip_id}.mp4)`
            : 'REMOTION 2.5D'}
        </div>
      )}
    </AbsoluteFill>
  );
};
