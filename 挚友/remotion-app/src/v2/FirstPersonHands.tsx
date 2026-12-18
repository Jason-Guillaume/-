import React from 'react';
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';

const STROKE = '#382B26';
const SKIN = '#FFF1E4';
const FONT_HAND = '"Kaiti SC", "STKaiti", "PingFang SC", cursive, serif';

/**
 * First-person animated 2D hands (directly inspired by viral hand-drawn MV tactile craft):
 *  - 'flipJournal': two hands open kraft scrapbook & turn page into golden ginkgo burst
 *  - 'packAndTape': hands fold kraft box flaps, pull cream tape across, pen writes farewell note stroke-by-stroke
 *  - 'peelStar': close-up fingers gently pinch and peel the curled white star sticker off umbrella handle
 */
export const FirstPersonHandScene: React.FC<{
  mode: 'flipJournal' | 'packAndTape' | 'peelStar';
  durationFrames: number;
}> = ({ mode, durationFrames }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  if (mode === 'flipJournal') {
    const handSlide = interpolate(frame, [0, 32], [260, 0], { extrapolateRight: 'clamp' });
    const flipProg = interpolate(frame, [30, 75], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const pageWidth = interpolate(flipProg, [0, 0.5, 1], [340, 20, 340]);
    const pageDir = flipProg < 0.5 ? 1 : -1;

    return (
      <AbsoluteFill style={{ background: '#302723' }}>
        <svg width="1920" height="1080" viewBox="0 0 1920 1080">
          {/* Warm wood desk surface */}
          <rect width="1920" height="1080" fill="#B69069" />
          <rect width="1920" height="1080" fill="url(#deskGrad)" />
          <defs>
            <radialGradient id="deskGrad" cx="35%" cy="30%" r="75%">
              <stop offset="0%" stopColor="rgba(255,232,184,0.35)" />
              <stop offset="100%" stopColor="rgba(32,26,38,0.68)" />
            </radialGradient>
          </defs>

          {/* Plum wine can left */}
          <g transform="translate(260, 290) rotate(-12)">
            <rect x="-54" y="-92" width="108" height="184" rx="18" fill="#B9D4B4" stroke={STROKE} strokeWidth="5" />
            <rect x="-54" y="-26" width="108" height="62" fill="#FFF8E8" stroke={STROKE} strokeWidth="3" />
            <text x="0" y="14" textAnchor="middle" fontSize="22" fill={STROKE} fontWeight="700">
              3% 梅子酒
            </text>
          </g>

          {/* Kraft scrapbook centered */}
          <g transform="translate(960, 540)">
            {/* Left open cover */}
            <rect x="-360" y="-250" width="360" height="500" rx="16" fill="#DEC4A0" stroke={STROKE} strokeWidth="6" />
            <rect x="-340" y="-230" width="335" height="460" rx="10" fill="#FFF9ED" stroke={STROKE} strokeWidth="3" />
            {/* Right open page */}
            <rect x="0" y="-250" width="360" height="500" rx="16" fill="#DEC4A0" stroke={STROKE} strokeWidth="6" />
            <rect x="5" y="-230" width="335" height="460" rx="10" fill="#FFF9ED" stroke={STROKE} strokeWidth="3" />

            {/* Handwritten log & golden ginkgo leaf on open spread */}
            <text x="-295" y="-140" fontFamily={FONT_HAND} fontSize="34" fill="#4A3B32">
              2019 – 2025
            </text>
            <text x="-295" y="-82" fontFamily={FONT_HAND} fontSize="28" fill="#7D5E46">
              最好的战友手册 ★
            </text>
            <rect x="-285" y="-30" width="210" height="190" rx="8" fill="#FBE8BE" stroke={STROKE} strokeWidth="3" transform="rotate(-4 -180 65)" />
            <text x="-180" y="138" textAnchor="middle" fontFamily={FONT_HAND} fontSize="24" fill="#4A3B32">
              2019.10 天台画星
            </text>

            {/* Turning sheet animated */}
            <rect
              x={pageDir === 1 ? 0 : -pageWidth}
              y="-230"
              width={pageWidth}
              height="460"
              rx="8"
              fill="#FFFDF5"
              stroke={STROKE}
              strokeWidth="4"
            />
          </g>

          {/* Animated Right First-Person Hand flipping the page */}
          <g
            transform={`translate(${1260 - flipProg * 540 + handSlide}, ${620 - Math.sin(flipProg * Math.PI) * 90}) rotate(${-18 - flipProg * 14})`}
          >
            {/* Beige cardigan sleeve */}
            <rect x="70" y="34" width="360" height="104" rx="22" fill="#EFE2CB" stroke={STROKE} strokeWidth="5.5" />
            {/* Hand & thumb */}
            <path
              d="M 75 44 C 24 38 -18 52 -24 78 C -28 96 -6 112 24 114 L 78 118 Z"
              fill={SKIN}
              stroke={STROKE}
              strokeWidth="5"
              strokeLinejoin="round"
            />
            <path d="M 10 56 C -14 54 -22 68 -8 76" fill="none" stroke={STROKE} strokeWidth="4" strokeLinecap="round" />
          </g>
        </svg>
      </AbsoluteFill>
    );
  }

  if (mode === 'packAndTape') {
    const tapeProg = interpolate(frame, [10, 62], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const penProg = interpolate(frame, [68, 150], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const noteText = '谢谢你陪我走过这一程。';
    const shownChars = Math.floor(penProg * noteText.length);
    const penX = 1045 + penProg * 230;
    const penY = 472 + Math.sin(frame * 0.65) * 6;
    const sealPop = spring({ frame: Math.max(0, frame - 60), fps, config: { damping: 14 } });

    return (
      <AbsoluteFill style={{ background: '#E6D6C0' }}>
        <svg width="1920" height="1080" viewBox="0 0 1920 1080">
          {/* Bright awake wood table */}
          <rect width="1920" height="1080" fill="#D5B289" />
          <line x1="0" y1="220" x2="1920" y2="220" stroke="rgba(74,59,50,0.12)" strokeWidth="4" />
          <line x1="0" y1="840" x2="1920" y2="840" stroke="rgba(74,59,50,0.12)" strokeWidth="4" />

          {/* Kraft keepsake storage box */}
          <g transform="translate(960, 540)">
            <rect x="-410" y="-275" width="820" height="550" rx="18" fill="#D7AE7F" stroke={STROKE} strokeWidth="7" />
            <line x1="-410" y1="0" x2="410" y2="0" stroke={STROKE} strokeWidth="5" />
            {/* Box corner subtle shadow */}
            <rect x="-392" y="-257" width="784" height="514" rx="10" fill="none" stroke="rgba(255,248,235,0.28)" strokeWidth="4" />

            {/* Masking tape pulled straight across center seam */}
            <rect
              x="-418"
              y="-34"
              width={836 * tapeProg}
              height="68"
              fill="#F7F0DF"
              stroke={STROKE}
              strokeWidth="4.5"
              opacity={0.94}
            />

            {/* Pale yellow sticky note on top-right lid */}
            <g transform={`translate(70, -210) rotate(3) scale(${0.85 + sealPop * 0.15})`}>
              <rect x="0" y="0" width="295" height="170" rx="6" fill="#FFF3B0" stroke={STROKE} strokeWidth="4.5" />
              <text x="22" y="54" fontFamily={FONT_HAND} fontSize="28" fill="#5E4D3E">
                2019 – 2025
              </text>
              <text x="22" y="112" fontFamily={FONT_HAND} fontSize="30" fill="#2A2420" fontWeight="600">
                {noteText.slice(0, shownChars)}
              </text>
            </g>
          </g>

          {/* Tape pulling hand (phase 1: frames 0..66) */}
          {frame < 72 && (
            <g transform={`translate(${542 + tapeProg * 840}, 538)`}>
              <circle cx="0" cy="0" r="34" fill="#F7F0DF" stroke={STROKE} strokeWidth="5" />
              <circle cx="0" cy="0" r="14" fill="#C9A276" stroke={STROKE} strokeWidth="4" />
              {/* Right hand gripping tape roll */}
              <path
                d="M 24 -28 C 72 -38 112 -18 112 12 C 112 38 72 48 24 34 Z"
                fill={SKIN}
                stroke={STROKE}
                strokeWidth="5"
              />
              <rect x="100" y="-34" width="320" height="92" rx="20" fill="#EFE2CB" stroke={STROKE} strokeWidth="5.5" />
            </g>
          )}

          {/* Writing pen hand (phase 2: frames 66..end) */}
          {frame >= 66 && (
            <g transform={`translate(${penX}, ${penY})`}>
              {/* Black gel pen */}
              <g transform="rotate(-38)">
                <rect x="0" y="-8" width="160" height="16" rx="6" fill="#2E3746" stroke={STROKE} strokeWidth="3.5" />
                <polygon points="0,-7 -22,0 0,7" fill="#EAE6DF" stroke={STROKE} strokeWidth="3" />
              </g>
              {/* Hand holding pen */}
              <path
                d="M 30 0 C 84 -18 136 8 134 52 C 132 82 76 86 36 58 Z"
                fill={SKIN}
                stroke={STROKE}
                strokeWidth="5"
              />
              <rect x="116" y="12" width="380" height="96" rx="22" fill="#EFE2CB" stroke={STROKE} strokeWidth="5.5" transform="rotate(14 116 40)" />
            </g>
          )}
        </svg>
      </AbsoluteFill>
    );
  }

  // mode === 'peelStar': close-up fingers pinching & cleanly peeling the curled star sticker off umbrella handle
  const peel = interpolate(frame, [12, durationFrames - 12], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill style={{ background: '#F4EDE2' }}>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        <rect width="1920" height="1080" fill="#F2E9DB" />
        {/* Crisp warm room light glow */}
        <circle cx="960" cy="480" r="460" fill="rgba(255,252,240,0.75)" />

        {/* Close-up curved white transparent umbrella handle */}
        <g transform="translate(880, 560)">
          <line x1="0" y1="-440" x2="0" y2="110" stroke="#9AA5B2" strokeWidth="20" strokeLinecap="round" />
          <path
            d="M 0 100 C 0 260 185 260 185 120"
            fill="none"
            stroke="#FFFFFF"
            strokeWidth="44"
            strokeLinecap="round"
          />
          <path
            d="M 0 100 C 0 260 185 260 185 120"
            fill="none"
            stroke={STROKE}
            strokeWidth="7"
            strokeLinecap="round"
          />
          {/* Faint residue mark left behind */}
          <circle cx="0" cy="-20" r="24" fill="rgba(200,188,172,0.32)" />
        </g>

        {/* Tiny star sticker lifting cleanly away with fingers */}
        <g transform={`translate(${880 + peel * 210}, ${540 - peel * 110}) rotate(${peel * 22})`}>
          <circle cx="0" cy="0" r="34" fill="#FFFDF5" stroke={STROKE} strokeWidth="4" />
          <path
            d="M 0 -22 L 6 -6 L 23 -5 L 10 5 L 14 21 L 0 12 L -14 21 L -10 5 L -23 -5 L -6 -6 Z"
            fill="#FFE07D"
            stroke={STROKE}
            strokeWidth="3"
          />
        </g>

        {/* Pinching fingers & beige knit sleeve */}
        <g transform={`translate(${910 + peel * 210}, ${542 - peel * 110})`}>
          <path
            d="M -4 -18 C 46 -46 118 -40 144 -6 L 144 58 C 102 74 44 68 -2 34 C -16 24 -12 8 6 6 C -14 0 -18 -10 -4 -18 Z"
            fill={SKIN}
            stroke={STROKE}
            strokeWidth="5.5"
          />
          <rect x="132" y="-36" width="460" height="128" rx="28" fill="#EFE2CB" stroke={STROKE} strokeWidth="6" />
        </g>
      </svg>
    </AbsoluteFill>
  );
};
