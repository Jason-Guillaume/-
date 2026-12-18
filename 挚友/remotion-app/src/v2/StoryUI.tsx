import React from 'react';
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';

const STROKE = '#382B26';
const FONT_ROUND =
  '"PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Yuanti SC", system-ui, sans-serif';
const FONT_HAND = '"Kaiti SC", "STKaiti", "PingFang SC", cursive, serif';

/** Mini hand-drawn Q-version chibi avatar matching our exact actors! */
export const ChibiMiniAvatar: React.FC<{ who: 'linyu' | 'suqing' | 'guchuan'; size?: number }> = ({
  who,
  size = 56,
}) => {
  const bg = who === 'linyu' ? '#E9E0CE' : who === 'suqing' ? '#FCE7A9' : '#CFD9E5';
  const hair = who === 'linyu' ? '#4C382E' : who === 'suqing' ? '#7D543D' : '#262B35';

  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 64 64"
      style={{ flexShrink: 0, borderRadius: 14, border: `2.5px solid ${STROKE}`, background: bg }}
    >
      {who === 'suqing' && <circle cx="32" cy="11" r="8" fill={hair} stroke={STROKE} strokeWidth="2" />}
      <circle cx="32" cy="36" r="19" fill="#FFF1E4" stroke={STROKE} strokeWidth="2.4" />
      <path
        d="M 13 36 C 12 18 22 14 32 14 C 44 14 52 20 51 36 C 46 26 40 24 32 28 C 24 24 18 26 13 36 Z"
        fill={hair}
        stroke={STROKE}
        strokeWidth="2.2"
      />
      <circle cx="25" cy="38" r="2.8" fill={STROKE} />
      <circle cx="39" cy="38" r="2.8" fill={STROKE} />
      <path d="M 29 45 Q 32 48 35 45" fill="none" stroke={STROKE} strokeWidth="2" strokeLinecap="round" />
      {who === 'linyu' && (
        <g fill="none" stroke="#7A8899" strokeWidth="1.8">
          <circle cx="25" cy="38" r="6" />
          <circle cx="39" cy="38" r="6" />
          <line x1="31" y1="38" x2="33" y2="38" />
        </g>
      )}
      {who === 'suqing' && <circle cx="43" cy="21" r="3" fill="#FFE07D" stroke={STROKE} strokeWidth="1.2" />}
    </svg>
  );
};

/** KTV-grade bold rounded white lyrics with thick dark outline & golden-yellow character-by-character karaoke wipe! */
export const KaraokeLyricsBar: React.FC<{
  text: string;
  startFrame: number;
  endFrame: number;
}> = ({ text, startFrame, endFrame }) => {
  const frame = useCurrentFrame();
  if (frame < startFrame || frame > endFrame) return null;

  const progress = interpolate(frame, [startFrame + 4, endFrame - 8], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fadeOp = interpolate(
    frame,
    [startFrame, startFrame + 6, endFrame - 6, endFrame],
    [0, 1, 1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <div
      style={{
        position: 'absolute',
        left: 0,
        right: 0,
        bottom: 36,
        zIndex: 85,
        display: 'flex',
        justifyContent: 'center',
        pointerEvents: 'none',
        opacity: fadeOp,
      }}
    >
      <div style={{ position: 'relative', display: 'inline-block' }}>
        {/* Base thick outlined white text */}
        <div
          style={{
            fontFamily: FONT_ROUND,
            fontSize: 44,
            fontWeight: 800,
            letterSpacing: 3,
            color: '#FFFFFF',
            WebkitTextStroke: '9px #261E1B',
            paintOrder: 'stroke fill',
            textShadow: '0 4px 12px rgba(0,0,0,0.45)',
            whiteSpace: 'nowrap',
          }}
        >
          {text}
        </div>
        {/* Karaoke golden-yellow wipe layer */}
        <div
          style={{
            position: 'absolute',
            inset: 0,
            fontFamily: FONT_ROUND,
            fontSize: 44,
            fontWeight: 800,
            letterSpacing: 3,
            color: '#FFD449',
            WebkitTextStroke: '9px #261E1B',
            paintOrder: 'stroke fill',
            whiteSpace: 'nowrap',
            clipPath: `inset(0 ${100 - progress}% 0 0)`,
          }}
        >
          {text}
        </div>
      </div>
    </div>
  );
};

/** Torn-edge diary paper strip pinned at top-left (like "No.28 每个下雨的晚上，等她的车开走") */
export const TornDiaryStrip: React.FC<{
  numberTag: string;
  content: string;
  enterFrame?: number;
}> = ({ numberTag, content, enterFrame = 12 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame: Math.max(0, frame - enterFrame), fps, config: { damping: 14 } });
  if (frame < enterFrame) return null;

  return (
    <div
      style={{
        position: 'absolute',
        left: 72,
        top: 54,
        zIndex: 70,
        transform: `translateY(${(1 - pop) * -40}px) rotate(-1.2deg)`,
        opacity: pop,
        pointerEvents: 'none',
      }}
    >
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          gap: 18,
          padding: '14px 36px 14px 26px',
          background: '#FFFDF6',
          border: `4px solid ${STROKE}`,
          borderRadius: '6px 18px 14px 6px',
          boxShadow: '6px 8px 0 rgba(36, 28, 24, 0.25)',
        }}
      >
        <span
          style={{
            fontFamily: FONT_HAND,
            fontSize: 28,
            fontWeight: 700,
            color: '#C84B3B',
          }}
        >
          {numberTag}
        </span>
        <span
          style={{
            fontFamily: FONT_HAND,
            fontSize: 32,
            fontWeight: 600,
            color: STROKE,
            letterSpacing: 1.5,
          }}
        >
          {content}
        </span>
      </div>
    </div>
  );
};

/** Crisp white thick-outlined time era tag (like "十年前·高一") */
export const EraTagPill: React.FC<{ label: string }> = ({ label }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 14 } });
  return (
    <div
      style={{
        position: 'absolute',
        left: 72,
        top: 56,
        zIndex: 70,
        padding: '10px 28px',
        background: '#FFFDF7',
        border: `4.5px solid ${STROKE}`,
        borderRadius: 14,
        boxShadow: '5px 6px 0 rgba(36, 28, 24, 0.22)',
        fontFamily: FONT_ROUND,
        fontSize: 30,
        fontWeight: 800,
        color: STROKE,
        letterSpacing: 2,
        transform: `scale(${0.8 + pop * 0.2})`,
        opacity: pop,
      }}
    >
      {label}
    </div>
  );
};

/** Hand-drawn comic speech bubble */
export const ComicSpeechBubble: React.FC<{
  text: string;
  x: number;
  y: number;
  enterFrame?: number;
}> = ({ text, x, y, enterFrame = 10 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame < enterFrame) return null;
  const pop = spring({ frame: frame - enterFrame, fps, config: { damping: 12 } });

  return (
    <div
      style={{
        position: 'absolute',
        left: x,
        top: y,
        zIndex: 72,
        padding: '12px 26px',
        background: '#FFFFFF',
        border: `4.5px solid ${STROKE}`,
        borderRadius: 32,
        fontFamily: FONT_ROUND,
        fontSize: 30,
        fontWeight: 800,
        color: STROKE,
        boxShadow: '4px 6px 0 rgba(36, 28, 24, 0.2)',
        transform: `scale(${pop})`,
        transformOrigin: 'left bottom',
        whiteSpace: 'nowrap',
      }}
    >
      {text}
    </div>
  );
};

/**
 * Hand-drawn unified-stroke WeChat Phone Scene (matching the exact 2D illustrated world!)
 * Includes real Q-version chibi avatars, typing, panic shake, recall menu, gray notice, & cat sticker reply!
 */
export const HandDrawnWeChatRecallScene: React.FC<{ durationFrames: number }> = ({
  durationFrames,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const confession = '其实这六年，我从来没只想当你最好的朋友。';
  const joke = '刚发错群了哈哈，晚安！';

  // Timeline inside 240 frames (8 seconds):
  // 0..78: fast typing confession
  // 84: send bubble -> 84..122 hold + panic sweat!
  // 122..140: long-press dark Recall menu pops
  // 142: turns into gray "你撤回了一条消息"
  // 150..186: hurried joke sent
  // 198..240: Su Qing instant warm reply + cute cat emoji!
  const typedCount = Math.floor(
    interpolate(frame, [6, 76], [0, confession.length], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    })
  );
  const sentConfession = frame >= 84;
  const showMenu = frame >= 118 && frame < 142;
  const recalled = frame >= 142;
  const jokeSent = frame >= 178;
  const suqingReplied = frame >= 202;

  const shakeX = frame >= 106 && frame <= 122 ? Math.sin(frame * 4.5) * 9 : 0;
  const sendPop = spring({ frame: Math.max(0, frame - 84), fps, config: { damping: 14 } });
  const jokePop = spring({ frame: Math.max(0, frame - 178), fps, config: { damping: 14 } });
  const replyPop = spring({ frame: Math.max(0, frame - 202), fps, config: { damping: 14 } });
  const scale = interpolate(frame, [0, durationFrames], [0.97, 1.03]);

  return (
    <AbsoluteFill
      style={{
        background: 'radial-gradient(circle at 50% 42%, #3D456E 0%, #242A45 100%)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      {/* Unified thick-stroke hand-drawn phone frame */}
      <div
        style={{
          width: 640,
          height: 870,
          borderRadius: 46,
          background: '#F6F3EC',
          border: `8px solid ${STROKE}`,
          boxShadow: '12px 18px 0 rgba(18, 22, 38, 0.42)',
          overflow: 'hidden',
          display: 'flex',
          flexDirection: 'column',
          fontFamily: FONT_ROUND,
          transform: `translateX(${shakeX}px) scale(${scale})`,
          position: 'relative',
        }}
      >
        {/* Top bar */}
        <div
          style={{
            height: 44,
            background: '#EEEAE0',
            padding: '0 26px',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            fontSize: 18,
            fontWeight: 700,
            color: STROKE,
          }}
        >
          <span>23:47</span>
          <span>5G ▮▮▮</span>
        </div>
        {/* Chat header */}
        <div
          style={{
            height: 68,
            background: '#EEEAE0',
            borderBottom: `3px solid ${STROKE}`,
            padding: '0 24px',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            color: STROKE,
          }}
        >
          <span style={{ fontSize: 30, fontWeight: 800 }}>‹</span>
          <span style={{ fontSize: 26, fontWeight: 800 }}>晴子☀️</span>
          <span style={{ fontSize: 24, fontWeight: 800 }}>···</span>
        </div>

        {/* Message feed */}
        <div style={{ flex: 1, padding: '24px 24px 100px', position: 'relative' }}>
          <div style={{ textAlign: 'center', fontSize: 17, color: '#8A8177', marginBottom: 20 }}>
            今天 23:47
          </div>

          {/* Confession bubble or recalled notice */}
          {sentConfession && !recalled && (
            <div style={{ position: 'relative', marginBottom: 20 }}>
              <div
                style={{
                  display: 'flex',
                  flexDirection: 'row-reverse',
                  alignItems: 'flex-start',
                  gap: 14,
                  opacity: sendPop,
                  transform: `translateY(${(1 - sendPop) * 18}px)`,
                }}
              >
                <ChibiMiniAvatar who="linyu" size={56} />
                <div
                  style={{
                    maxWidth: 410,
                    background: '#A4ED7C',
                    border: `3.5px solid ${STROKE}`,
                    borderRadius: 20,
                    padding: '14px 20px',
                    fontSize: 24,
                    fontWeight: 700,
                    color: STROKE,
                    lineHeight: 1.45,
                  }}
                >
                  {confession}
                </div>
              </div>

              {/* Panic sweat badge beside phone bubble */}
              {frame >= 100 && (
                <div
                  style={{
                    position: 'absolute',
                    left: 34,
                    top: -10,
                    fontSize: 34,
                  }}
                >
                  💦
                </div>
              )}

              {/* Long-press Recall dark comic popover */}
              {showMenu && (
                <div
                  style={{
                    position: 'absolute',
                    right: 84,
                    top: -62,
                    background: '#2E2A2B',
                    border: `3px solid ${STROKE}`,
                    color: '#FFFFFF',
                    borderRadius: 14,
                    padding: '10px 20px',
                    display: 'flex',
                    gap: 20,
                    fontSize: 20,
                    fontWeight: 700,
                  }}
                >
                  <span style={{ opacity: 0.6 }}>复制</span>
                  <span style={{ color: '#FFD449', transform: 'scale(1.12)' }}>撤回</span>
                </div>
              )}
            </div>
          )}

          {recalled && (
            <div
              style={{
                textAlign: 'center',
                color: '#888078',
                fontSize: 19,
                fontWeight: 600,
                margin: '10px 0 24px',
              }}
            >
              你撤回了一条消息
            </div>
          )}

          {jokeSent && (
            <div
              style={{
                display: 'flex',
                flexDirection: 'row-reverse',
                alignItems: 'flex-start',
                gap: 14,
                marginBottom: 22,
                opacity: jokePop,
                transform: `translateY(${(1 - jokePop) * 16}px)`,
              }}
            >
              <ChibiMiniAvatar who="linyu" size={56} />
              <div
                style={{
                  background: '#A4ED7C',
                  border: `3.5px solid ${STROKE}`,
                  borderRadius: 20,
                  padding: '14px 20px',
                  fontSize: 23,
                  fontWeight: 700,
                  color: STROKE,
                }}
              >
                {joke}
              </div>
            </div>
          )}

          {suqingReplied && (
            <div
              style={{
                display: 'flex',
                alignItems: 'flex-start',
                gap: 14,
                opacity: replyPop,
                transform: `translateY(${(1 - replyPop) * 16}px)`,
              }}
            >
              <ChibiMiniAvatar who="suqing" size={56} />
              <div
                style={{
                  maxWidth: 410,
                  background: '#FFFFFF',
                  border: `3.5px solid ${STROKE}`,
                  borderRadius: 20,
                  padding: '14px 20px',
                  fontSize: 23,
                  fontWeight: 700,
                  color: STROKE,
                  lineHeight: 1.45,
                }}
              >
                哈哈少喝点！早点睡呀阿屿，明早降温记得穿外套 🐱
              </div>
            </div>
          )}
        </div>

        {/* Bottom hand-drawn input bar */}
        <div
          style={{
            position: 'absolute',
            left: 0,
            right: 0,
            bottom: 0,
            background: '#EEEAE0',
            borderTop: `3px solid ${STROKE}`,
            padding: '14px 18px 20px',
            display: 'flex',
            gap: 12,
            alignItems: 'center',
          }}
        >
          <div
            style={{
              flex: 1,
              minHeight: 46,
              background: '#FFFFFF',
              border: `3px solid ${STROKE}`,
              borderRadius: 14,
              padding: '8px 14px',
              fontSize: 21,
              fontWeight: 600,
              color: STROKE,
            }}
          >
            {!sentConfession
              ? confession.slice(0, typedCount)
              : recalled && !jokeSent
                ? joke.slice(
                    0,
                    Math.floor(
                      interpolate(frame, [148, 174], [0, joke.length], {
                        extrapolateLeft: 'clamp',
                        extrapolateRight: 'clamp',
                      })
                    )
                  )
                : ''}
          </div>
          <div
            style={{
              padding: '10px 22px',
              borderRadius: 14,
              background: !sentConfession && typedCount === confession.length ? '#F27D83' : '#D5D0C5',
              border: `3px solid ${STROKE}`,
              color: !sentConfession && typedCount === confession.length ? '#FFFFFF' : STROKE,
              fontSize: 20,
              fontWeight: 800,
            }}
          >
            发送
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
