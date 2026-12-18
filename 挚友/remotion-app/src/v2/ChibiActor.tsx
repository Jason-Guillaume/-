import React from 'react';

export type CharacterId = 'linyu' | 'suqing' | 'guchuan';
export type OutfitEra = 'college' | 'work' | 'spring';
export type EyeMode =
  | 'normal'
  | 'happy'
  | 'sad'
  | 'shock'
  | 'teary'
  | 'closed_calm'
  | 'squint_blush';
export type MouthMode =
  | 'gentle'
  | 'smile_open'
  | 'sad_line'
  | 'o_shock'
  | 'pout'
  | 'shout'
  | 'sigh';
export type EmotionBadge = 'none' | 'cloud' | 'sweat' | 'bang' | 'sparkle' | 'music' | 'heart_tiny';

export interface ChibiActorProps {
  character: CharacterId;
  outfit?: OutfitEra;
  x?: number;
  y?: number;
  scale?: number;
  facing?: 1 | -1;
  /** Continuous time / frame driving breathing, hair sway, natural blink */
  frame: number;
  /** Articulated skeletal joint angles in degrees */
  headTilt?: number;
  bodyLean?: number;
  leftShoulderAngle?: number;
  leftElbowAngle?: number;
  rightShoulderAngle?: number;
  rightElbowAngle?: number;
  /** Walk/run cycle phase in radians; omit for standing/sitting */
  walkPhase?: number;
  isRunning?: boolean;
  isSeated?: boolean;
  /** Facial acting controls */
  eyeMode?: EyeMode;
  pupilX?: number;
  pupilY?: number;
  forceBlink?: boolean;
  blush?: number;
  tearProgress?: number; // 0..1 falling droplet below eye
  mouthMode?: MouthMode;
  emotionBadge?: EmotionBadge;
  /** Held props */
  holdUmbrella?: 'none' | 'clear_star' | 'clear_bare' | 'green_wide';
  umbrellaTilt?: number;
  holdCoffee?: boolean;
  holdTissue?: boolean;
  holdPhone?: boolean;
  windStrength?: number;
  /** Optional shoulder soak tint (S14 wet left shoulder!) */
  wetLeftShoulder?: boolean;
}

const STROKE = '#382B26';

/**
 * Fully articulated 2.5-head-tall healing Q-version character puppet.
 * Every joint (breathing torso, head tilt, natural blinking, pupil tracking,
 * upper+lower arms, walking/running legs, hair sway, teardrop, emotion badges)
 * animates smoothly at 30fps so characters genuinely ACT rather than slide statically.
 */
export const ChibiActor: React.FC<ChibiActorProps> = ({
  character,
  outfit = 'work',
  x = 0,
  y = 0,
  scale = 1,
  facing = 1,
  frame,
  headTilt = 0,
  bodyLean = 0,
  leftShoulderAngle = 14,
  leftElbowAngle = 6,
  rightShoulderAngle = -14,
  rightElbowAngle = -6,
  walkPhase,
  isRunning = false,
  isSeated = false,
  eyeMode = 'normal',
  pupilX = 0,
  pupilY = 0,
  forceBlink = false,
  blush = 0.25,
  tearProgress = 0,
  mouthMode = 'gentle',
  emotionBadge = 'none',
  holdUmbrella = 'none',
  umbrellaTilt = 0,
  holdCoffee = false,
  holdTissue = false,
  holdPhone = false,
  windStrength = 1,
  wetLeftShoulder = false,
}) => {
  // Continuous living idle motion (breathing + hair sway + natural blink every ~3.4s)
  const breath = Math.sin(frame * 0.085) * 2.2;
  const hairSway = Math.sin(frame * 0.11) * 3.2 * windStrength;
  const blinkCycle = (frame + (character === 'suqing' ? 37 : character === 'guchuan' ? 71 : 0)) % 102;
  const autoBlink = blinkCycle >= 97 && blinkCycle <= 100;
  const isBlinking = forceBlink || autoBlink;

  // Leg swing + vertical bounce during walking / running
  const isMoving = walkPhase !== undefined;
  const legAmp = isRunning ? 42 : 24;
  const leftLegAngle = isMoving ? Math.sin(walkPhase) * legAmp : isSeated ? -75 : 0;
  const rightLegAngle = isMoving ? -Math.sin(walkPhase) * legAmp : isSeated ? -75 : 0;
  const stepBounce = isMoving
    ? -Math.abs(Math.sin(walkPhase)) * (isRunning ? 14 : 6)
    : 0;

  // Character palette specs
  const hairColor =
    character === 'linyu' ? '#4C382E' : character === 'suqing' ? '#7D543D' : '#262B35';
  const hairHighlight =
    character === 'linyu' ? '#6D5244' : character === 'suqing' ? '#A47558' : '#40485A';
  const skinColor = '#FFF1E4';
  const eyeIris =
    character === 'linyu' ? '#6B4E3D' : character === 'suqing' ? '#7B5338' : '#353E4D';

  const topColor =
    character === 'linyu'
      ? outfit === 'college'
        ? '#D7D9DE'
        : outfit === 'spring'
          ? '#8DA9C4'
          : '#EFE2CB'
      : character === 'suqing'
        ? outfit === 'college'
          ? '#FCE49B'
          : '#C99B6B'
        : '#30435B';

  const innerColor =
    character === 'suqing' && outfit === 'work' ? '#FCE49B' : '#FFFFFF';

  const pantsColor =
    character === 'linyu'
      ? outfit === 'college'
        ? '#555A64'
        : outfit === 'spring'
          ? '#DFCFAF'
          : '#5C6F87'
      : character === 'suqing'
        ? outfit === 'college'
          ? '#6B82A4'
          : '#F2ECE1'
        : '#3D3B3F';

  const renderEye = (cx: number, cy: number, side: -1 | 1) => {
    if (isBlinking || eyeMode === 'closed_calm') {
      return (
        <path
          d={`M ${cx - 11} ${cy + 2} Q ${cx} ${cy + 9} ${cx + 11} ${cy + 2}`}
          fill="none"
          stroke={STROKE}
          strokeWidth="3.2"
          strokeLinecap="round"
        />
      );
    }
    if (eyeMode === 'happy') {
      return (
        <path
          d={`M ${cx - 12} ${cy + 4} Q ${cx} ${cy - 9} ${cx + 12} ${cy + 4}`}
          fill="none"
          stroke={STROKE}
          strokeWidth="3.5"
          strokeLinecap="round"
        />
      );
    }
    if (eyeMode === 'squint_blush') {
      return (
        <path
          d={
            side === -1
              ? `M ${cx - 10} ${cy - 4} L ${cx + 8} ${cy + 2} L ${cx - 10} ${cy + 8}`
              : `M ${cx + 10} ${cy - 4} L ${cx - 8} ${cy + 2} L ${cx + 10} ${cy + 8}`
          }
          fill="none"
          stroke={STROKE}
          strokeWidth="3.2"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      );
    }

    const rX = eyeMode === 'shock' ? 11.5 : 10.5;
    const rY = eyeMode === 'shock' ? 13 : eyeMode === 'sad' ? 10 : 12;
    const px = Math.max(-4.5, Math.min(4.5, pupilX));
    const py = Math.max(-4, Math.min(4, pupilY));

    return (
      <g>
        {/* Sclera */}
        <ellipse cx={cx} cy={cy} rx={rX} ry={rY} fill="#FFFFFF" stroke={STROKE} strokeWidth="2.4" />
        {/* Iris */}
        <ellipse
          cx={cx + px}
          cy={cy + 1 + py}
          rx={rX * 0.72}
          ry={rY * 0.76}
          fill={eyeIris}
        />
        {/* Lower warm iris glow */}
        <ellipse
          cx={cx + px}
          cy={cy + 5 + py}
          rx={rX * 0.45}
          ry={rY * 0.28}
          fill="rgba(255,220,175,0.45)"
        />
        {/* Twin anime specular catchlights */}
        <circle cx={cx - 3.5 + px * 0.6} cy={cy - 4 + py * 0.6} r={3.6} fill="#FFFFFF" />
        <circle cx={cx + 3.5 + px * 0.6} cy={cy + 4 + py * 0.6} r={1.8} fill="#FFFFFF" />
        {/* Shimmering watery lower eyelid when teary */}
        {eyeMode === 'teary' && (
          <path
            d={`M ${cx - 9} ${cy + 8} Q ${cx} ${cy + 13} ${cx + 9} ${cy + 8}`}
            fill="none"
            stroke="#9BD4F5"
            strokeWidth="3.5"
            strokeLinecap="round"
            opacity={0.85}
          />
        )}
      </g>
    );
  };

  const renderMouth = () => {
    switch (mouthMode) {
      case 'smile_open':
        return (
          <path
            d="M -10 24 Q 0 38 10 24 Z"
            fill="#E98686"
            stroke={STROKE}
            strokeWidth="2.4"
            strokeLinejoin="round"
          />
        );
      case 'shout':
        return (
          <ellipse cx="0" cy="27" rx="9" ry="11" fill="#E98686" stroke={STROKE} strokeWidth="2.5" />
        );
      case 'o_shock':
        return (
          <ellipse cx="0" cy="28" rx="5.5" ry="7" fill="#E89090" stroke={STROKE} strokeWidth="2.3" />
        );
      case 'sad_line':
        return (
          <path
            d="M -8 30 Q 0 24 8 30"
            fill="none"
            stroke={STROKE}
            strokeWidth="2.5"
            strokeLinecap="round"
          />
        );
      case 'pout':
        return (
          <path
            d="M -7 28 Q 0 25 7 29"
            fill="none"
            stroke={STROKE}
            strokeWidth="2.5"
            strokeLinecap="round"
          />
        );
      case 'sigh':
        return (
          <ellipse cx="0" cy="29" rx="4.5" ry="3.2" fill="#E39995" stroke={STROKE} strokeWidth="2" />
        );
      default:
        return (
          <path
            d="M -7 26 Q 0 32 7 26"
            fill="none"
            stroke={STROKE}
            strokeWidth="2.5"
            strokeLinecap="round"
          />
        );
    }
  };

  const renderEyebrows = () => {
    const worried = eyeMode === 'sad' || eyeMode === 'teary' || eyeMode === 'shock';
    return (
      <g stroke={hairColor} strokeWidth="2.8" strokeLinecap="round" fill="none">
        {worried ? (
          <>
            <path d="M -34 -16 Q -24 -20 -15 -24" />
            <path d="M 34 -16 Q 24 -20 15 -24" />
          </>
        ) : (
          <>
            <path d="M -33 -21 Q -23 -25 -14 -21" />
            <path d="M 14 -21 Q 23 -25 33 -21" />
          </>
        )}
      </g>
    );
  };

  const renderEmotionBadge = () => {
    if (emotionBadge === 'none') return null;
    const floatY = Math.sin(frame * 0.16) * 4;
    if (emotionBadge === 'cloud') {
      return (
        <g transform={`translate(56, ${-98 + floatY})`}>
          <path
            d="M -22 10 H 22 C 32 10 35 -5 23 -8 C 22 -22 2 -27 -8 -16 C -21 -21 -34 -8 -27 5 C -26 8 -24 10 -22 10 Z"
            fill="#66768D"
            stroke={STROKE}
            strokeWidth="2.6"
          />
          <line x1="-10" y1="14" x2="-14" y2="26" stroke="#85A7CC" strokeWidth="2.5" strokeLinecap="round" />
          <line x1="4" y1="14" x2="0" y2="26" stroke="#85A7CC" strokeWidth="2.5" strokeLinecap="round" />
        </g>
      );
    }
    if (emotionBadge === 'sweat') {
      return (
        <g transform={`translate(62, ${-34 + Math.abs(floatY)})`}>
          <path
            d="M 0 -14 C 9 -2 10 8 0 12 C -10 8 -9 -2 0 -14 Z"
            fill="#BCE4FA"
            stroke={STROKE}
            strokeWidth="2.3"
          />
          <circle cx="-2.5" cy="1" r="2.2" fill="#FFFFFF" />
        </g>
      );
    }
    if (emotionBadge === 'bang') {
      const pop = 1 + Math.sin(frame * 0.35) * 0.08;
      return (
        <g transform={`translate(-54, ${-78 + floatY}) scale(${pop})`}>
          <rect x="-5" y="-26" width="10" height="28" rx="5" fill="#FF6B6B" stroke={STROKE} strokeWidth="2.4" />
          <circle cx="0" cy="12" r="5.5" fill="#FF6B6B" stroke={STROKE} strokeWidth="2.4" />
        </g>
      );
    }
    if (emotionBadge === 'sparkle') {
      const sc = 0.85 + Math.abs(Math.sin(frame * 0.18)) * 0.35;
      return (
        <g transform={`translate(68, ${-74 + floatY}) scale(${sc})`}>
          <path
            d="M 0 -18 Q 3 -3 18 0 Q 3 3 0 18 Q -3 3 -18 0 Q -3 -3 0 -18 Z"
            fill="#FFE27A"
            stroke={STROKE}
            strokeWidth="2"
          />
        </g>
      );
    }
    if (emotionBadge === 'music') {
      return (
        <g transform={`translate(-76, ${-68 + floatY}) rotate(${Math.sin(frame * 0.14) * 10})`}>
          <path d="M 0 10 V -14 L 18 -18 V 6" fill="none" stroke={STROKE} strokeWidth="3" strokeLinecap="round" />
          <ellipse cx="-4" cy="11" rx="6" ry="4.5" fill="#F29F75" stroke={STROKE} strokeWidth="2.2" />
          <ellipse cx="14" cy="7" rx="6" ry="4.5" fill="#F29F75" stroke={STROKE} strokeWidth="2.2" />
        </g>
      );
    }
    return null;
  };

  return (
    <g transform={`translate(${x}, ${y + stepBounce}) scale(${scale * facing}, ${scale})`}>
      {/* Soft grounded shadow */}
      {!isSeated && (
        <ellipse cx="0" cy="158" rx="44" ry="11" fill="rgba(36, 30, 28, 0.18)" />
      )}

      {/* Articulated body group */}
      <g transform={`rotate(${bodyLean}, 0, 88)`}>
        {/* Back hair for Su Qing */}
        {character === 'suqing' && (
          <g transform={`translate(0, ${breath * 0.5}) rotate(${hairSway * 0.45}, 0, -20)`}>
            {outfit === 'college' ? (
              <>
                <circle cx="0" cy="-94" r="24" fill={hairColor} stroke={STROKE} strokeWidth="3.2" />
                <path
                  d="M -18 -86 Q 0 -78 18 -86"
                  fill="none"
                  stroke="#FCE49B"
                  strokeWidth="5"
                  strokeLinecap="round"
                />
              </>
            ) : (
              <path
                d="M -42 -10 Q -54 34 -34 54 Q -14 44 -10 20 Z"
                fill={hairColor}
                stroke={STROKE}
                strokeWidth="3.2"
              />
            )}
          </g>
        )}

        {/* LEGS (hidden cleanly when seated behind desk/counter) */}
        {!isSeated && (
          <g transform="translate(0, 100)">
            {/* Left leg */}
            <g transform={`translate(-14, 0) rotate(${leftLegAngle})`}>
              <rect
                x="-9"
                y="0"
                width="18"
                height="44"
                rx="8"
                fill={character === 'suqing' && outfit === 'college' ? skinColor : pantsColor}
                stroke={STROKE}
                strokeWidth="3"
              />
              <ellipse
                cx="3"
                cy="48"
                rx="14"
                ry="8"
                fill={character === 'guchuan' ? '#4B362A' : '#FFFFFF'}
                stroke={STROKE}
                strokeWidth="3"
              />
            </g>
            {/* Right leg */}
            <g transform={`translate(14, 0) rotate(${rightLegAngle})`}>
              <rect
                x="-9"
                y="0"
                width="18"
                height="44"
                rx="8"
                fill={character === 'suqing' && outfit === 'college' ? skinColor : pantsColor}
                stroke={STROKE}
                strokeWidth="3"
              />
              <ellipse
                cx="3"
                cy="48"
                rx="14"
                ry="8"
                fill={character === 'guchuan' ? '#4B362A' : '#FFFFFF'}
                stroke={STROKE}
                strokeWidth="3"
              />
            </g>
          </g>
        )}

        {/* BACK ARM (Left arm) */}
        <g transform={`translate(-28, ${48 + breath}) rotate(${leftShoulderAngle})`}>
          <rect x="-8" y="0" width="16" height="30" rx="8" fill={topColor} stroke={STROKE} strokeWidth="3" />
          <g transform={`translate(0, 24) rotate(${leftElbowAngle})`}>
            <rect x="-7" y="0" width="14" height="24" rx="7" fill={topColor} stroke={STROKE} strokeWidth="3" />
            <circle cx="0" cy="26" r="8" fill={skinColor} stroke={STROKE} strokeWidth="2.8" />
            {holdCoffee && (
              <g transform={`translate(0, 26) rotate(${-(leftShoulderAngle + leftElbowAngle)})`}>
                <path d="M -10 -24 L 10 -24 L 8 4 L -8 4 Z" fill="#FFFDF8" stroke={STROKE} strokeWidth="2.6" />
                <rect x="-10.5" y="-14" width="21" height="10" fill="#D9B791" stroke={STROKE} strokeWidth="2" />
                <rect x="-12" y="-29" width="24" height="6" rx="2" fill="#4A3B32" />
              </g>
            )}
          </g>
        </g>

        {/* TORSO */}
        <g transform={`translate(0, ${40 + breath})`}>
          {/* Coat / cardigan / hoodie body */}
          <path
            d={
              character === 'guchuan'
                ? 'M -32 0 L 32 0 L 38 78 L -38 78 Z'
                : 'M -28 0 L 28 0 L 32 62 L -32 62 Z'
            }
            fill={topColor}
            stroke={STROKE}
            strokeWidth="3.2"
            strokeLinejoin="round"
          />
          {/* Wet left shoulder stain for S14 rain sacrifice */}
          {wetLeftShoulder && (
            <path
              d="M -28 0 L -8 0 L -10 26 L -31 28 Z"
              fill="#A59782"
              opacity="0.72"
            />
          )}
          {/* Inner shirt V / crew panel */}
          <path d="M -11 0 L 11 0 L 9 54 L -9 54 Z" fill={innerColor} stroke={STROKE} strokeWidth="2.2" />
          {/* College pinafore skirt for Su Qing */}
          {character === 'suqing' && outfit === 'college' && (
            <>
              <path d="M -22 24 L 22 24 L 32 64 L -32 64 Z" fill="#6B82A4" stroke={STROKE} strokeWidth="3" />
              <line x1="-14" y1="2" x2="-14" y2="24" stroke="#6B82A4" strokeWidth="6" />
              <line x1="14" y1="2" x2="14" y2="24" stroke="#6B82A4" strokeWidth="6" />
            </>
          )}
          {/* Scarf for Gu Chuan or Su Qing work era */}
          {(character === 'guchuan' || (character === 'suqing' && outfit === 'work')) && (
            <g>
              <rect
                x="-26"
                y="-4"
                width="52"
                height="16"
                rx="8"
                fill={character === 'guchuan' ? '#D6D8DC' : '#EFE3CE'}
                stroke={STROKE}
                strokeWidth="2.6"
              />
              <path
                d="M 8 10 L 20 10 L 22 44 L 8 44 Z"
                fill={character === 'guchuan' ? '#D6D8DC' : '#E7D5B8'}
                stroke={STROKE}
                strokeWidth="2.5"
              />
            </g>
          )}
          {/* Lin Yu canvas tote strap + bag charm */}
          {character === 'linyu' && outfit !== 'college' && (
            <g>
              <line x1="18" y1="2" x2="26" y2="56" stroke="#FAF3E5" strokeWidth="7" strokeLinecap="round" />
              <line x1="18" y1="2" x2="26" y2="56" stroke={STROKE} strokeWidth="2" />
              {outfit === 'work' ? (
                <g transform={`translate(24, 34) rotate(${hairSway * 1.4})`}>
                  <rect x="-5" y="0" width="10" height="14" rx="3" fill="#F6C667" stroke={STROKE} strokeWidth="2" />
                </g>
              ) : (
                <g transform={`translate(24, 34) rotate(${hairSway * 1.6})`}>
                  <polygon points="0,-6 12,4 2,8 -6,2" fill="#E6EEF7" stroke={STROKE} strokeWidth="2" />
                </g>
              )}
            </g>
          )}
        </g>

        {/* FRONT ARM (Right arm) + Props */}
        <g transform={`translate(28, ${48 + breath}) rotate(${rightShoulderAngle})`}>
          <rect x="-8" y="0" width="16" height="30" rx="8" fill={topColor} stroke={STROKE} strokeWidth="3" />
          <g transform={`translate(0, 24) rotate(${rightElbowAngle})`}>
            <rect x="-7" y="0" width="14" height="24" rx="7" fill={topColor} stroke={STROKE} strokeWidth="3" />
            <circle cx="0" cy="26" r="8" fill={skinColor} stroke={STROKE} strokeWidth="2.8" />

            {/* Held Tissue */}
            {holdTissue && (
              <path
                d="M 2 18 L 18 12 L 22 28 L 6 32 Z"
                fill="#FFFFFF"
                stroke={STROKE}
                strokeWidth="2"
              />
            )}

            {/* Held Phone */}
            {holdPhone && (
              <rect
                x="-6"
                y="14"
                width="16"
                height="26"
                rx="3"
                fill="#2F3542"
                stroke={STROKE}
                strokeWidth="2"
              />
            )}

            {/* Held Umbrella — counter-rotated against shoulder+elbow so canopy ALWAYS stays upright + exact umbrellaTilt! */}
            {holdUmbrella !== 'none' && (
              <g
                transform={`translate(0, 24) rotate(${-(rightShoulderAngle + rightElbowAngle) + umbrellaTilt})`}
              >
                {/* Stick */}
                <line x1="0" y1="8" x2="0" y2="-168" stroke={STROKE} strokeWidth="3.6" strokeLinecap="round" />
                {/* Curved handle */}
                <path
                  d="M 0 8 C 0 22 14 22 14 10"
                  fill="none"
                  stroke={holdUmbrella === 'green_wide' ? '#8C6239' : '#FFFFFF'}
                  strokeWidth="4.6"
                  strokeLinecap="round"
                />
                {/* Tiny star sticker on handle */}
                {holdUmbrella === 'clear_star' && (
                  <circle cx="0" cy="-6" r="5" fill="#FFFDF5" stroke="#D9A84E" strokeWidth="1.5" />
                )}
                {/* Canopy */}
                <path
                  d={
                    holdUmbrella === 'green_wide'
                      ? 'M -138 -126 Q 0 -208 138 -126 Q 68 -138 0 -126 Q -68 -138 -138 -126 Z'
                      : 'M -104 -126 Q 0 -196 104 -126 Q 52 -134 0 -126 Q -52 -134 -104 -126 Z'
                  }
                  fill={
                    holdUmbrella === 'green_wide'
                      ? '#355A4F'
                      : 'rgba(225, 240, 255, 0.56)'
                  }
                  stroke={STROKE}
                  strokeWidth="3.2"
                  strokeLinejoin="round"
                />
              </g>
            )}
          </g>
        </g>

        {/* ARTICULATED HEAD */}
        <g transform={`translate(0, ${-18 + breath * 0.8}) rotate(${headTilt}, 0, 52)`}>
          {/* Ears */}
          <circle cx="-54" cy="6" r="10" fill={skinColor} stroke={STROKE} strokeWidth="3" />
          <circle cx="54" cy="6" r="10" fill={skinColor} stroke={STROKE} strokeWidth="3" />
          {/* Su Qing signature tiny silver star stud on left ear */}
          {character === 'suqing' && (
            <path
              d="M -55 7 L -53 11 L -49 13 L -53 15 L -55 19 L -57 15 L -61 13 L -57 11 Z"
              fill="#FFFFFF"
              stroke="#8A99AD"
              strokeWidth="1.4"
            />
          )}

          {/* Face circle (classic adorable 2.5-head chibi roundness) */}
          <ellipse cx="0" cy="0" rx="54" ry="49" fill={skinColor} stroke={STROKE} strokeWidth="3.4" />

          {/* Cheek blush */}
          {blush > 0 && (
            <g opacity={blush}>
              <ellipse cx="-30" cy="18" rx="11" ry="6" fill="#F59E96" />
              <ellipse cx="30" cy="18" rx="11" ry="6" fill="#F59E96" />
            </g>
          )}

          {/* Eyes, Eyebrows, Nose, Mouth */}
          {renderEyebrows()}
          {renderEye(-23, 2, -1)}
          {renderEye(23, 2, 1)}
          <path d="M 0 11 L 2 15" stroke={STROKE} strokeWidth="2" strokeLinecap="round" opacity="0.55" />
          {renderMouth()}

          {/* Falling glistening teardrop */}
          {tearProgress > 0 && (
            <g
              transform={`translate(-31, ${14 + tearProgress * 30})`}
              opacity={Math.sin(Math.min(1, tearProgress) * Math.PI)}
            >
              <path
                d="M 0 -7 C 5 0 6 6 0 9 C -6 6 -5 0 0 -7 Z"
                fill="#B8E4FA"
                stroke="#4D89B0"
                strokeWidth="1.8"
              />
              <circle cx="-1.5" cy="2" r="1.5" fill="#FFFFFF" />
            </g>
          )}

          {/* Lin Yu signature thin round silver glasses (NEVER on Gu Chuan!) */}
          {character === 'linyu' && (
            <g fill="rgba(255,255,255,0.14)" stroke="#8C99A8" strokeWidth="2.6">
              <circle cx="-23" cy="3" r="17" />
              <circle cx="23" cy="3" r="17" />
              <line x1="-6" y1="3" x2="6" y2="3" />
              <line x1="-40" y1="2" x2="-52" y2="1" />
              <line x1="40" y1="2" x2="52" y2="1" />
            </g>
          )}

          {/* HAIR CAP & BANGS (with gentle wind sway!) */}
          <g transform={`rotate(${hairSway * 0.25}, 0, -45)`}>
            {character === 'linyu' && (
              <path
                d="M -58 6 C -64 -44 -34 -68 2 -66 C 42 -66 64 -40 58 6 C 54 -14 44 -26 34 -14 C 24 -28 8 -30 -4 -10 C -14 -28 -30 -26 -38 -12 C -46 -22 -54 -12 -58 6 Z"
                fill={hairColor}
                stroke={STROKE}
                strokeWidth="3.2"
                strokeLinejoin="round"
              />
            )}
            {character === 'suqing' && (
              <>
                <path
                  d="M -58 10 C -62 -44 -32 -66 0 -66 C 34 -66 62 -44 58 10 C 52 -12 42 -24 30 -14 C 18 -28 4 -24 0 -10 C -6 -24 -20 -28 -32 -14 C -44 -24 -52 -12 -58 10 Z"
                  fill={hairColor}
                  stroke={STROKE}
                  strokeWidth="3.2"
                  strokeLinejoin="round"
                />
                {/* Cute golden star hairclip */}
                <path
                  d="M 32 -44 L 35 -36 L 43 -35 L 37 -30 L 38 -22 L 31 -26 L 24 -22 L 26 -30 L 20 -35 L 28 -36 Z"
                  fill="#FFE07D"
                  stroke={STROKE}
                  strokeWidth="2"
                />
              </>
            )}
            {character === 'guchuan' && (
              /* Neat sleek side-parted dark charcoal hair, clearly distinct from Lin Yu */
              <path
                d="M -56 2 C -58 -42 -28 -64 4 -64 C 38 -64 60 -40 56 2 C 50 -16 36 -28 16 -26 C 12 -14 4 -24 -8 -24 C -24 -24 -44 -14 -56 2 Z"
                fill={hairColor}
                stroke={STROKE}
                strokeWidth="3.2"
                strokeLinejoin="round"
              />
            )}
            {/* Soft watercolor hair highlight arc */}
            <path
              d="M -28 -44 Q 0 -54 28 -42"
              fill="none"
              stroke={hairHighlight}
              strokeWidth="4.5"
              strokeLinecap="round"
              opacity="0.5"
            />
          </g>

          {/* Comic emotion signifier */}
          {renderEmotionBadge()}
        </g>
      </g>
    </g>
  );
};
