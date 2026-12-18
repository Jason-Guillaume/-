import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame } from 'remotion';

/** Deterministic pseudo-random helper so every render frame is 100% reproducible */
function seeded(seed: number): number {
  const x = Math.sin(seed * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
}

/** Global fine cold-press watercolor paper grain + subtle cinema vignette */
export const PaperGrainOverlay: React.FC<{ enabled?: boolean }> = ({ enabled = true }) => {
  const frame = useCurrentFrame();
  if (!enabled) return null;
  // 12fps subtle tactile grain shift to eliminate sterile digital flatness
  const boilStep = Math.floor(frame / 2.5) % 4;
  const offsetX = (boilStep % 2) * 3;
  const offsetY = Math.floor(boilStep / 2) * 3;

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 90 }}>
      {/* Fine SVG paper grain texture */}
      <svg
        width="100%"
        height="100%"
        style={{
          opacity: 0.085,
          mixBlendMode: 'multiply',
          transform: `translate(${offsetX}px, ${offsetY}px) scale(1.02)`,
        }}
      >
        <filter id="watercolor-paper-grain">
          <feTurbulence
            type="fractalNoise"
            baseFrequency="0.72"
            numOctaves={3}
            seed={17}
            stitchTiles="stitch"
          />
          <feColorMatrix type="saturate" values="0.18" />
        </filter>
        <rect width="100%" height="100%" filter="url(#watercolor-paper-grain)" />
      </svg>

      {/* Delicate warm-dark film vignette */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          background:
            'radial-gradient(ellipse at center, rgba(0,0,0,0) 58%, rgba(28,34,46,0.22) 100%)',
        }}
      />
    </AbsoluteFill>
  );
};

/** Translucent slanting rain streaks */
export const RainOverlay: React.FC<{
  intensity?: 'light' | 'medium' | 'heavy';
  tint?: string;
}> = ({ intensity = 'medium', tint = 'rgba(210, 228, 250, 0.36)' }) => {
  const frame = useCurrentFrame();
  const count = intensity === 'heavy' ? 88 : intensity === 'medium' ? 54 : 30;
  const speed = intensity === 'heavy' ? 38 : intensity === 'medium' ? 28 : 20;

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', overflow: 'hidden', zIndex: 30 }}>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        {Array.from({ length: count }).map((_, i) => {
          const baseX = seeded(i * 3 + 1) * 2120 - 100;
          const baseY = seeded(i * 3 + 2) * 1280;
          const len = 36 + seeded(i * 3 + 3) * 58;
          const spd = speed * (0.75 + seeded(i * 5 + 4) * 0.55);
          const y = ((baseY + frame * spd) % 1240) - 100;
          const x = baseX - (y * 0.14);
          const op = 0.25 + seeded(i * 7 + 2) * 0.55;
          return (
            <line
              key={i}
              x1={x}
              y1={y}
              x2={x - len * 0.15}
              y2={y + len}
              stroke={tint}
              strokeWidth={intensity === 'heavy' ? 2 : 1.4}
              strokeLinecap="round"
              opacity={op}
            />
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

/** Soft glowing winter snowflakes */
export const SnowOverlay: React.FC<{ count?: number }> = ({ count = 48 }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', overflow: 'hidden', zIndex: 30 }}>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        {Array.from({ length: count }).map((_, i) => {
          const bx = seeded(i * 4 + 10) * 1920;
          const by = seeded(i * 4 + 11) * 1080;
          const r = 2.2 + seeded(i * 4 + 12) * 4.8;
          const vy = 1.4 + seeded(i * 4 + 13) * 2.4;
          const sway = Math.sin(frame * 0.04 + i) * (18 + r * 3);
          const x = (bx + sway + 1920) % 1920;
          const y = (by + frame * vy) % 1120 - 20;
          return (
            <circle
              key={i}
              cx={x}
              cy={y}
              r={r}
              fill="rgba(255, 249, 232, 0.78)"
              opacity={0.4 + seeded(i + 99) * 0.55}
            />
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

/** Fluttering golden autumn ginkgo leaves (ambient or S09 transition burst) */
export const GinkgoOverlay: React.FC<{
  count?: number;
  burstProgress?: number;
}> = ({ count = 24, burstProgress }) => {
  const frame = useCurrentFrame();
  const isBurst = burstProgress !== undefined;

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', overflow: 'hidden', zIndex: 35 }}>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        {Array.from({ length: count }).map((_, i) => {
          const sx = seeded(i * 6 + 1) * 2040 - 60;
          const sy = seeded(i * 6 + 2) * 1080;
          const size = 14 + seeded(i * 6 + 3) * 18;
          const speed = 2.6 + seeded(i * 6 + 4) * 3.2;
          const rot = (seeded(i * 6 + 5) * 360 + frame * (1.8 + seeded(i) * 2.5)) % 360;
          const x = isBurst
            ? interpolate(burstProgress, [0, 1], [960 + (sx - 960) * 0.2, sx + 380])
            : ((sx + frame * speed * 1.15 + Math.sin(frame * 0.05 + i) * 35) % 2100) - 90;
          const y = isBurst
            ? interpolate(burstProgress, [0, 1], [1080, sy - 260])
            : ((sy + frame * speed * 0.72) % 1180) - 50;
          const opacity = isBurst
            ? interpolate(burstProgress, [0, 0.15, 0.85, 1], [0, 0.95, 0.9, 0])
            : 0.72;

          return (
            <g
              key={i}
              transform={`translate(${x}, ${y}) rotate(${rot}) scale(${size / 20})`}
              opacity={opacity}
            >
              <path
                d="M0 10 C-14 0 -16 -14 -3 -16 C-1 -12 1 -12 3 -16 C16 -14 14 0 0 10 Z"
                fill={i % 2 === 0 ? '#F6C667' : '#F2A65A'}
                stroke="#8A5A2B"
                strokeWidth="1"
              />
              <line x1="0" y1="10" x2="0" y2="17" stroke="#8A5A2B" strokeWidth="1.2" />
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

/** Soft curling warm steam wisps */
export const SteamOverlay: React.FC<{ x?: number; y?: number }> = ({ x = 940, y = 660 }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 28 }}>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        {[0, 1, 2, 3].map((i) => {
          const cycle = ((frame + i * 24) % 96) / 96;
          const cy = y - cycle * 190;
          const cx = x + (i - 1.5) * 42 + Math.sin(cycle * Math.PI * 2 + i) * 18;
          const opacity = Math.sin(cycle * Math.PI) * 0.36;
          const r = 24 + cycle * 44;
          return (
            <ellipse
              key={i}
              cx={cx}
              cy={cy}
              rx={r * 0.75}
              ry={r * 1.1}
              fill="rgba(255, 250, 240, 0.75)"
              opacity={opacity}
              style={{ filter: 'blur(14px)' }}
            />
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

/** Golden spring morning floating dust motes & gentle sunbeam shimmer */
export const DawnDustOverlay: React.FC<{ count?: number }> = ({ count = 40 }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 28 }}>
      <div
        style={{
          position: 'absolute',
          inset: 0,
          background:
            'linear-gradient(125deg, rgba(255,244,210,0.16) 0%, rgba(255,232,175,0.04) 48%, rgba(184,220,242,0.06) 100%)',
        }}
      />
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        {Array.from({ length: count }).map((_, i) => {
          const x = (seeded(i * 5 + 21) * 1920 + Math.sin(frame * 0.02 + i) * 24 + 1920) % 1920;
          const y = (seeded(i * 5 + 22) * 1080 - frame * (0.45 + seeded(i) * 0.5) + 1080) % 1080;
          const r = 1.8 + seeded(i * 5 + 23) * 3.8;
          const pulse = 0.3 + 0.5 * Math.abs(Math.sin(frame * 0.045 + i));
          return (
            <circle key={i} cx={x} cy={y} r={r} fill="#FFF7DC" opacity={pulse * 0.75} />
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

/** Passing warm car headlight bokeh sweep across rainy window glass (S25 & S28) */
export const HeadlightSweepOverlay: React.FC<{ startFrame?: number; duration?: number }> = ({
  startFrame = 25,
  duration = 95,
}) => {
  const frame = useCurrentFrame();
  const progress = interpolate(frame, [startFrame, startFrame + duration], [-0.25, 1.25], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const opacity = interpolate(
    frame,
    [startFrame, startFrame + duration * 0.4, startFrame + duration * 0.7, startFrame + duration],
    [0, 0.34, 0.28, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 32, mixBlendMode: 'screen' }}>
      <div
        style={{
          position: 'absolute',
          top: -120,
          left: `${progress * 100}%`,
          width: 460,
          height: 1320,
          transform: 'rotate(16deg)',
          background:
            'linear-gradient(90deg, rgba(255,220,145,0) 0%, rgba(255,224,155,0.65) 50%, rgba(255,220,145,0) 100%)',
          opacity,
          filter: 'blur(38px)',
        }}
      />
    </AbsoluteFill>
  );
};

/** S41 Epilogue signature moment: amber lamp halo snaps cleanly OFF in 2 frames at clickFrame */
export const LampClickHaloOverlay: React.FC<{
  clickFrame?: number;
  lampX?: number;
  lampY?: number;
  starX?: number;
  starY?: number;
}> = ({ clickFrame = 120, lampX = 710, lampY = 175, starX = 1350, starY = 62 }) => {
  const frame = useCurrentFrame();
  // Lamp stays warmly lit until clickFrame, then snaps cleanly OFF in 2 frames ("咔嗒")
  const lampOpacity = interpolate(frame, [clickFrame - 1, clickFrame + 1], [0.85, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  // After click, the crisp morning star twinkles subtly in the dawn sky
  const starScale =
    frame < clickFrame
      ? 0.65
      : 0.85 + 0.28 * Math.sin((frame - clickFrame) * 0.14);
  const starOpacity = interpolate(frame, [clickFrame, clickFrame + 24], [0.3, 0.95], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill style={{ pointerEvents: 'none', zIndex: 34 }}>
      {/* Warm amber glow over bulb before 4:54 */}
      {lampOpacity > 0.01 && (
        <div
          style={{
            position: 'absolute',
            left: lampX - 180,
            top: lampY - 180,
            width: 360,
            height: 360,
            borderRadius: '50%',
            background:
              'radial-gradient(circle, rgba(255,225,130,0.92) 0%, rgba(246,198,103,0.45) 35%, rgba(246,198,103,0) 72%)',
            opacity: lampOpacity,
            mixBlendMode: 'screen',
          }}
        />
      )}

      {/* Subtle gleaming 4-point morning star shimmer */}
      <svg
        width="1920"
        height="1080"
        viewBox="0 0 1920 1080"
        style={{ position: 'absolute', inset: 0 }}
      >
        <g transform={`translate(${starX}, ${starY}) scale(${starScale})`} opacity={starOpacity}>
          <path
            d="M0 -24 Q2 -2 24 0 Q2 2 0 24 Q-2 2 -24 0 Q-2 -2 0 -24 Z"
            fill="#FFFDF5"
            style={{ filter: 'drop-shadow(0 0 10px rgba(255,250,220,0.95))' }}
          />
        </g>
      </svg>
    </AbsoluteFill>
  );
};
