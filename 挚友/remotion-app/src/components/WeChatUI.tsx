import React from 'react';
import {
  AbsoluteFill,
  Img,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import { getAssetUrl } from '../data/assetMap';

const FONT_UI =
  '"PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", system-ui, sans-serif';

const AvatarBadge: React.FC<{ who: 'linyu' | 'suqing' | 'guchuan'; size?: number }> = ({
  who,
  size = 54,
}) => {
  const palette = {
    linyu: { bg: '#E6DEC8', fg: '#4A3B32', label: '屿' },
    suqing: { bg: '#FCE6A4', fg: '#7A5424', label: '晴' },
    guchuan: { bg: '#CED8E2', fg: '#2C3E55', label: '川' },
  }[who];

  return (
    <div
      style={{
        width: size,
        height: size,
        borderRadius: 12,
        background: palette.bg,
        color: palette.fg,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        fontWeight: 600,
        fontSize: Math.round(size * 0.44),
        fontFamily: FONT_UI,
        flexShrink: 0,
        border: '1.5px solid rgba(74,59,50,0.16)',
        boxShadow: '0 2px 6px rgba(0,0,0,0.06)',
      }}
    >
      {palette.label}
    </div>
  );
};

const SleepingCatSticker: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <svg
    width={142 * scale}
    height={118 * scale}
    viewBox="0 0 142 118"
    style={{ filter: 'drop-shadow(0 4px 10px rgba(74,59,50,0.12))' }}
  >
    {/* Soft cozy quilt */}
    <path
      d="M16 96 Q20 58 72 56 Q124 58 128 96 Q72 108 16 96 Z"
      fill="#FBE8B6"
      stroke="#4A3B32"
      strokeWidth="2.4"
    />
    <path d="M36 66 Q72 74 108 66" fill="none" stroke="#E5B96F" strokeWidth="2" />
    {/* Cute sleepy cat head */}
    <ellipse cx="70" cy="54" rx="28" ry="23" fill="#FFFDF8" stroke="#4A3B32" strokeWidth="2.4" />
    {/* Ears */}
    <path d="M47 40 L42 22 L59 34 Z" fill="#FFFDF8" stroke="#4A3B32" strokeWidth="2.4" strokeLinejoin="round" />
    <path d="M93 40 L98 22 L81 34 Z" fill="#FFFDF8" stroke="#4A3B32" strokeWidth="2.4" strokeLinejoin="round" />
    <path d="M48 36 L46 27 L55 34 Z" fill="#F8C8C4" />
    <path d="M92 36 L94 27 L85 34 Z" fill="#F8C8C4" />
    {/* Sleeping eyes + pink cheeks */}
    <path d="M55 54 Q60 59 65 54" fill="none" stroke="#4A3B32" strokeWidth="2.2" strokeLinecap="round" />
    <path d="M75 54 Q80 59 85 54" fill="none" stroke="#4A3B32" strokeWidth="2.2" strokeLinecap="round" />
    <ellipse cx="52" cy="60" rx="5.5" ry="3.2" fill="#F6B2AC" opacity="0.7" />
    <ellipse cx="88" cy="60" rx="5.5" ry="3.2" fill="#F6B2AC" opacity="0.7" />
    <path d="M67 60 Q70 63 73 60" fill="none" stroke="#4A3B32" strokeWidth="2" strokeLinecap="round" />
    {/* Zzz */}
    <text x="102" y="34" fill="#8B7A6E" fontSize="15" fontWeight="600" fontFamily={FONT_UI}>
      z
    </text>
    <text x="112" y="23" fill="#8B7A6E" fontSize="19" fontWeight="600" fontFamily={FONT_UI}>
      Z
    </text>
  </svg>
);

const PhoneShell: React.FC<{
  children: React.ReactNode;
  headerTitle: string;
  timeText?: string;
  theme?: 'night' | 'day';
  scale?: number;
  translateX?: number;
  translateY?: number;
  rotateX?: number;
  opacity?: number;
  saturation?: number;
  reflectionOpacity?: number;
}> = ({
  children,
  headerTitle,
  timeText = '23:47',
  theme = 'night',
  scale = 1,
  translateX = 0,
  translateY = 0,
  rotateX = 0,
  opacity = 1,
  saturation = 1,
  reflectionOpacity = 0.08,
}) => {
  const isDay = theme === 'day';
  const bg = isDay ? '#F3F2EE' : '#ECEBE7';
  const headerBg = isDay ? '#F8F7F4' : '#E7E5DF';

  return (
    <div
      style={{
        position: 'absolute',
        inset: 0,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        opacity,
        perspective: 1400,
      }}
    >
      <div
        style={{
          width: 680,
          height: 920,
          borderRadius: 48,
          background: bg,
          border: '10px solid #2A2E35',
          boxShadow: isDay
            ? '0 28px 80px rgba(40,48,62,0.28), 0 0 0 2px rgba(255,255,255,0.4)'
            : '0 32px 100px rgba(8,14,26,0.72), 0 0 80px rgba(170,205,245,0.16)',
          overflow: 'hidden',
          display: 'flex',
          flexDirection: 'column',
          fontFamily: FONT_UI,
          transform: `translate(${translateX}px, ${translateY}px) scale(${scale}) rotateX(${rotateX}deg)`,
          filter: `saturate(${saturation})`,
          position: 'relative',
        }}
      >
        {/* Top status bar */}
        <div
          style={{
            height: 44,
            background: headerBg,
            padding: '0 28px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            fontSize: 18,
            fontWeight: 600,
            color: '#2B2B2B',
          }}
        >
          <span>{timeText}</span>
          <div style={{ display: 'flex', gap: 8, alignItems: 'center', opacity: 0.78 }}>
            <span style={{ fontSize: 15 }}>5G</span>
            <div
              style={{
                width: 28,
                height: 14,
                borderRadius: 4,
                border: '1.8px solid #2B2B2B',
                padding: 2,
                display: 'flex',
              }}
            >
              <div style={{ width: '74%', height: '100%', background: '#2B2B2B', borderRadius: 1.5 }} />
            </div>
          </div>
        </div>

        {/* Navigation header */}
        <div
          style={{
            height: 66,
            background: headerBg,
            borderBottom: '1px solid rgba(74,59,50,0.12)',
            padding: '0 24px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
          }}
        >
          <span style={{ fontSize: 28, color: '#333', fontWeight: 400 }}>‹</span>
          <span style={{ fontSize: 24, fontWeight: 600, color: '#1F1F1F', letterSpacing: 0.4 }}>
            {headerTitle}
          </span>
          <span style={{ fontSize: 24, color: '#333', letterSpacing: 2 }}>···</span>
        </div>

        {/* Content body */}
        <div style={{ flex: 1, position: 'relative', overflow: 'hidden', padding: '22px 24px' }}>
          {children}
        </div>

        {/* Faint reflective glass + subtle hand-drawn face reflection */}
        {reflectionOpacity > 0 && (
          <div
            style={{
              position: 'absolute',
              inset: 0,
              pointerEvents: 'none',
              background:
                'linear-gradient(132deg, rgba(255,255,255,0.22) 0%, rgba(255,255,255,0) 42%, rgba(160,195,235,0.06) 100%)',
              opacity: reflectionOpacity * 5,
            }}
          />
        )}
      </div>
    </div>
  );
};

const ChatBubble: React.FC<{
  side: 'left' | 'right';
  who: 'linyu' | 'suqing' | 'guchuan';
  text?: string;
  children?: React.ReactNode;
  opacity?: number;
  translateY?: number;
  highlight?: boolean;
}> = ({ side, who, text, children, opacity = 1, translateY = 0, highlight = false }) => {
  const isRight = side === 'right';
  return (
    <div
      style={{
        display: 'flex',
        flexDirection: isRight ? 'row-reverse' : 'row',
        alignItems: 'flex-start',
        gap: 14,
        marginBottom: 20,
        opacity,
        transform: `translateY(${translateY}px)`,
      }}
    >
      <AvatarBadge who={who} size={52} />
      <div
        style={{
          maxWidth: 430,
          background: isRight ? '#95EC69' : '#FFFFFF',
          color: '#1C1C1C',
          padding: children ? '12px 14px' : '15px 20px',
          borderRadius: 16,
          fontSize: 23,
          lineHeight: 1.52,
          boxShadow: highlight
            ? '0 0 0 3px rgba(7,193,96,0.45), 0 8px 20px rgba(0,0,0,0.14)'
            : '0 2px 8px rgba(40,35,30,0.07)',
          border: '1px solid rgba(74,59,50,0.08)',
          wordBreak: 'break-word',
        }}
      >
        {text ?? children}
      </div>
    </div>
  );
};

const InputBar: React.FC<{ text: string; sendActive?: boolean; cursor?: boolean }> = ({
  text,
  sendActive = false,
  cursor = true,
}) => {
  const frame = useCurrentFrame();
  const blink = Math.floor(frame / 12) % 2 === 0;
  return (
    <div
      style={{
        position: 'absolute',
        left: 0,
        right: 0,
        bottom: 0,
        background: '#F6F5F1',
        borderTop: '1px solid rgba(74,59,50,0.12)',
        padding: '14px 20px 24px',
        display: 'flex',
        alignItems: 'center',
        gap: 12,
      }}
    >
      <div
        style={{
          flex: 1,
          minHeight: 50,
          borderRadius: 12,
          background: '#FFFFFF',
          border: '1px solid rgba(74,59,50,0.12)',
          padding: '10px 16px',
          fontSize: 21,
          color: '#222',
          lineHeight: 1.4,
        }}
      >
        {text}
        {cursor && blink && (
          <span
            style={{
              display: 'inline-block',
              width: 2.5,
              height: 22,
              background: '#07C160',
              marginLeft: 2,
              verticalAlign: 'text-bottom',
            }}
          />
        )}
      </div>
      <div
        style={{
          padding: '10px 20px',
          borderRadius: 10,
          background: sendActive ? '#07C160' : '#D9D8D3',
          color: sendActive ? '#FFFFFF' : '#7B7A76',
          fontSize: 20,
          fontWeight: 600,
          transform: sendActive ? 'scale(1.03)' : 'scale(1)',
        }}
      >
        发送
      </div>
    </div>
  );
};

/** Master dispatcher for all 13 WeChat & Phone Screen UI overlays */
export const WeChatUiOverlay: React.FC<{ uiId: string; durationFrames: number }> = ({
  uiId,
  durationFrames,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // UI_03 (S03, 0:10-0:15): Pinned list screen wake-up
  if (uiId === 'UI_03') {
    const fadeIn = interpolate(frame, [0, 14], [0, 1], { extrapolateRight: 'clamp' });
    const scale = interpolate(frame, [0, durationFrames], [0.98, 1.04]);
    const pulse = 0.06 + 0.06 * Math.sin(frame * 0.12);
    return (
      <AbsoluteFill style={{ zIndex: 45 }}>
        <PhoneShell headerTitle="微信" timeText="23:47" scale={scale} opacity={fadeIn}>
          {/* Pinned row */}
          <div
            style={{
              background: `rgba(232, 236, 240, ${0.75 + pulse})`,
              margin: '-22px -24px 0',
              padding: '20px 26px',
              display: 'flex',
              alignItems: 'center',
              gap: 18,
              borderBottom: '1px solid rgba(74,59,50,0.1)',
            }}
          >
            <AvatarBadge who="suqing" size={64} />
            <div style={{ flex: 1 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <span style={{ fontSize: 25, fontWeight: 600, color: '#1A1A1A' }}>晴子☀️</span>
                <span style={{ fontSize: 17, color: '#8F8E8A' }}>21:14</span>
              </div>
              <div style={{ fontSize: 20, color: '#7A7975', marginTop: 6 }}>
                今天加班有点晚，明天再聊呀~
              </div>
            </div>
          </div>
          {/* Secondary muted rows */}
          {[
            { name: '设计项目推进群', preview: '林屿：终版切图已上传', time: '19:40' },
            { name: '大学老友群 (6)', preview: '老周：周末有人约饭吗', time: '18:05' },
            { name: '房东阿姨', preview: '本月水电单已发你啦', time: '昨天' },
          ].map((row, idx) => (
            <div
              key={idx}
              style={{
                margin: '0 -24px',
                padding: '18px 26px',
                display: 'flex',
                alignItems: 'center',
                gap: 18,
                borderBottom: '1px solid rgba(74,59,50,0.07)',
                opacity: 0.62,
              }}
            >
              <div
                style={{
                  width: 60,
                  height: 60,
                  borderRadius: 12,
                  background: '#DCDAD3',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontSize: 22,
                  color: '#6E6B64',
                }}
              >
                {row.name[0]}
              </div>
              <div style={{ flex: 1 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span style={{ fontSize: 22, color: '#2E2E2E' }}>{row.name}</span>
                  <span style={{ fontSize: 16, color: '#999' }}>{row.time}</span>
                </div>
                <div style={{ fontSize: 18, color: '#888', marginTop: 6 }}>{row.preview}</div>
              </div>
            </div>
          ))}
        </PhoneShell>
      </AbsoluteFill>
    );
  }

  // UI_04 (S05, 0:23-0:31): Typing 6-year confession -> send -> 1.5s frozen reading pause
  if (uiId === 'UI_04') {
    const fullText = '其实这六年，我从来没只想当你最好的朋友。';
    const typeEnd = 150; // 5.0s typing
    const sendFrame = 175; // 5.83s send -> leaves ~2.1s static silence
    const chars = Math.floor(
      interpolate(frame, [8, typeEnd], [0, fullText.length], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    );
    const isSent = frame >= sendFrame;
    const pop = spring({ frame: Math.max(0, frame - sendFrame), fps, config: { damping: 16 } });
    const swayX = Math.sin(frame * 0.05) * 3;

    return (
      <AbsoluteFill style={{ zIndex: 45 }}>
        <PhoneShell headerTitle="晴子☀️" timeText="23:47" translateX={swayX} scale={1.03}>
          <div style={{ textAlign: 'center', color: '#8E8D89', fontSize: 17, marginBottom: 22 }}>
            23:47
          </div>
          {isSent && (
            <ChatBubble
              side="right"
              who="linyu"
              text={fullText}
              opacity={pop}
              translateY={(1 - pop) * 18}
            />
          )}
          <InputBar
            text={isSent ? '' : fullText.slice(0, chars)}
            sendActive={!isSent && chars === fullText.length}
            cursor={!isSent}
          />
        </PhoneShell>
      </AbsoluteFill>
    );
  }

  // UI_05 (S06, 0:31-0:39): Panic micro-shake -> long-press Recall -> gray notice -> hurried joke
  if (uiId === 'UI_05') {
    const menuAppear = 12;
    const recallFrame = 36; // 1.2s in
    const jokeStart = 66;
    const jokeSend = 156;
    const jokeText = '刚发错项目群了哈哈，晚安！';

    const shakeX =
      frame >= 4 && frame <= 14 ? Math.sin(frame * 4.2) * 8 : 0;
    const recalled = frame >= recallFrame;
    const sat = interpolate(frame, [recallFrame - 2, recallFrame + 10], [1, 0.78], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const scale = interpolate(frame, [0, 36, 80], [1.03, 1.09, 1.04], {
      extrapolateRight: 'clamp',
    });
    const jokeChars = Math.floor(
      interpolate(frame, [jokeStart, jokeSend - 12], [0, jokeText.length], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    );
    const jokeSent = frame >= jokeSend;
    const jokePop = spring({ frame: Math.max(0, frame - jokeSend), fps, config: { damping: 16 } });

    return (
      <AbsoluteFill style={{ zIndex: 45 }}>
        <PhoneShell
          headerTitle="晴子☀️"
          timeText="23:47"
          scale={scale}
          translateX={shakeX}
          saturation={sat}
        >
          <div style={{ textAlign: 'center', color: '#8E8D89', fontSize: 17, marginBottom: 22 }}>
            23:47
          </div>
          {!recalled ? (
            <div style={{ position: 'relative' }}>
              <ChatBubble
                side="right"
                who="linyu"
                text="其实这六年，我从来没只想当你最好的朋友。"
                highlight={frame >= menuAppear}
              />
              {frame >= menuAppear && (
                <div
                  style={{
                    position: 'absolute',
                    right: 76,
                    top: -54,
                    background: '#2C2C2E',
                    color: '#FFFFFF',
                    borderRadius: 12,
                    padding: '10px 18px',
                    display: 'flex',
                    gap: 22,
                    fontSize: 19,
                    boxShadow: '0 10px 26px rgba(0,0,0,0.35)',
                  }}
                >
                  <span style={{ opacity: 0.65 }}>复制</span>
                  <span style={{ opacity: 0.65 }}>转发</span>
                  <span
                    style={{
                      color: '#FFE082',
                      fontWeight: 700,
                      transform: frame >= recallFrame - 8 ? 'scale(1.14)' : 'scale(1)',
                    }}
                  >
                    撤回
                  </span>
                </div>
              )}
            </div>
          ) : (
            <div
              style={{
                textAlign: 'center',
                color: '#8C8C8C',
                fontSize: 19,
                margin: '16px 0 26px',
                letterSpacing: 0.5,
              }}
            >
              你撤回了一条消息
            </div>
          )}

          {jokeSent && (
            <ChatBubble
              side="right"
              who="linyu"
              text={jokeText}
              opacity={jokePop}
              translateY={(1 - jokePop) * 16}
            />
          )}

          <InputBar
            text={jokeSent || frame < jokeStart ? '' : jokeText.slice(0, jokeChars)}
            sendActive={!jokeSent && jokeChars === jokeText.length}
            cursor={frame >= jokeStart && !jokeSent}
          />
        </PhoneShell>
      </AbsoluteFill>
    );
  }

  // UI_06 (S07, 0:39-0:47): Instant warm reply + sleeping cat sticker, then dissolves to Lin Yu
  if (uiId === 'UI_06') {
    const pop1 = spring({ frame: Math.max(0, frame - 18), fps, config: { damping: 15 } });
    const pop2 = spring({ frame: Math.max(0, frame - 42), fps, config: { damping: 14 } });
    const fadeOut = interpolate(frame, [130, 170], [1, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });

    return (
      <AbsoluteFill style={{ zIndex: 45, opacity: fadeOut }}>
        <PhoneShell headerTitle="晴子☀️" timeText="23:48" scale={1.01}>
          <div style={{ textAlign: 'center', color: '#8C8C8C', fontSize: 18, marginBottom: 18 }}>
            你撤回了一条消息
          </div>
          <ChatBubble side="right" who="linyu" text="刚发错项目群了哈哈，晚安！" />
          {frame >= 18 && (
            <ChatBubble
              side="left"
              who="suqing"
              text="哈哈少喝点！早点睡呀阿屿，明早降温记得穿外套"
              opacity={pop1}
              translateY={(1 - pop1) * 16}
            />
          )}
          {frame >= 42 && (
            <div
              style={{
                display: 'flex',
                alignItems: 'flex-start',
                gap: 14,
                opacity: pop2,
                transform: `translateY(${(1 - pop2) * 16}px)`,
              }}
            >
              <AvatarBadge who="suqing" size={52} />
              <SleepingCatSticker />
            </div>
          )}
        </PhoneShell>
      </AbsoluteFill>
    );
  }

  // UI_07 (S08, 0:47-0:55): Scrolling warm care history -> focus on remark -> lock dark reflecting CHR_01
  if (uiId === 'UI_07') {
    const scrollY = interpolate(frame, [0, 145], [0, -290], {
      extrapolateRight: 'clamp',
    });
    const screenOff = interpolate(frame, [168, 198], [0, 0.92], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const history = [
      { side: 'right' as const, who: 'linyu' as const, text: '到家记得说一声，楼下路灯亮着呢' },
      { side: 'left' as const, who: 'suqing' as const, text: '刚进门啦！谢谢阿屿送我回来' },
      { side: 'right' as const, who: 'linyu' as const, text: '下班顺路给你带了温牛奶，放在门口啦' },
      { side: 'left' as const, who: 'suqing' as const, text: '哇救命恩人！你是最靠谱的阿屿！' },
      { side: 'right' as const, who: 'linyu' as const, text: '胃药放你门把上了，记得趁热喝水' },
      { side: 'left' as const, who: 'suqing' as const, text: '明天下雨我又忘带伞了怎么办哈哈' },
      { side: 'right' as const, who: 'linyu' as const, text: '没事，我包里永远多备一把透明伞' },
    ];

    return (
      <AbsoluteFill style={{ zIndex: 45 }}>
        <PhoneShell headerTitle="晴子☀️" timeText="23:49" scale={1.02}>
          <div style={{ transform: `translateY(${scrollY}px)` }}>
            {history.map((m, idx) => (
              <ChatBubble key={idx} side={m.side} who={m.who} text={m.text} />
            ))}
          </div>
          {/* Screen dimming to dark reflection of CHR_01 */}
          {screenOff > 0.01 && (
            <div
              style={{
                position: 'absolute',
                inset: 0,
                background: '#0F1520',
                opacity: screenOff,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
              }}
            >
              <Img
                src={getAssetUrl('CHR_01')}
                style={{
                  width: 520,
                  height: 520,
                  objectFit: 'contain',
                  opacity: screenOff * 0.28,
                  filter: 'blur(1.5px) brightness(0.85)',
                }}
              />
            </div>
          )}
        </PhoneShell>
      </AbsoluteFill>
    );
  }

  // UI_14 (S16, 1:52-1:59): Frosted PiP floating over rainy streetlamp cooling down
  if (uiId === 'UI_14') {
    const pop1 = spring({ frame: Math.max(0, frame - 18), fps, config: { damping: 16 } });
    const pop2 = spring({ frame: Math.max(0, frame - 52), fps, config: { damping: 16 } });
    const coolFade = interpolate(frame, [155, durationFrames], [1, 0.35], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });

    return (
      <AbsoluteFill
        style={{
          zIndex: 45,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'flex-end',
          paddingRight: 110,
          opacity: coolFade,
        }}
      >
        <div
          style={{
            width: 640,
            padding: '28px 30px',
            borderRadius: 28,
            background: 'rgba(246, 248, 252, 0.84)',
            backdropFilter: 'blur(14px)',
            boxShadow: '0 22px 54px rgba(14,22,38,0.34)',
            border: '1px solid rgba(255,255,255,0.6)',
            fontFamily: FONT_UI,
          }}
        >
          <div style={{ fontSize: 18, color: '#6E7A8A', marginBottom: 16, textAlign: 'center' }}>
            21:18
          </div>
          {frame >= 18 && (
            <ChatBubble
              side="left"
              who="suqing"
              text="阿屿，加班好累，顺路帮我带杯热饮好不好~"
              opacity={pop1}
              translateY={(1 - pop1) * 14}
            />
          )}
          {frame >= 52 && (
            <ChatBubble
              side="right"
              who="linyu"
              text="好，老地方等你"
              opacity={pop2}
              translateY={(1 - pop2) * 14}
            />
          )}
        </div>
      </AbsoluteFill>
    );
  }

  // UI_15 (S17, 1:59-2:04): Stretched time intervals showing quiet drift
  if (uiId === 'UI_15') {
    const gapExpand = interpolate(frame, [12, 80], [24, 150], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const replyPop = spring({ frame: Math.max(0, frame - 68), fps, config: { damping: 16 } });

    return (
      <AbsoluteFill style={{ zIndex: 45 }}>
        <PhoneShell headerTitle="晴子☀️" timeText="00:18" scale={1.01} saturation={0.85}>
          <div style={{ textAlign: 'center', color: '#8E8D89', fontSize: 18, marginBottom: 18 }}>
            昨天 18:20
          </div>
          <ChatBubble side="right" who="linyu" text="降温了，下班要接你吗？" />
          <div
            style={{
              height: gapExpand,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              color: '#9A9EA6',
              fontSize: 18,
              letterSpacing: 1,
            }}
          >
            {frame > 42 ? '今天 00:15' : '4 小时后...'}
          </div>
          {frame >= 68 && (
            <ChatBubble
              side="left"
              who="suqing"
              text="刚忙完不好意思呀！这周有事改天聚~"
              opacity={replyPop}
              translateY={(1 - replyPop) * 16}
            />
          )}
        </PhoneShell>
      </AbsoluteFill>
    );
  }

  // UI_17 (S21, 2:22-2:29): Gu Chuan's 2 gentle transparent frosted messages over convenience desk
  if (uiId === 'UI_17') {
    const p1 = spring({ frame: Math.max(0, frame - 8), fps, config: { damping: 18 } });
    const p2 = spring({ frame: Math.max(0, frame - 78), fps, config: { damping: 18 } });
    const fadeOut = interpolate(frame, [durationFrames - 20, durationFrames], [1, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });

    return (
      <AbsoluteFill
        style={{
          zIndex: 48,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: '0 160px',
          opacity: fadeOut,
        }}
      >
        <div
          style={{
            width: 820,
            padding: '34px 38px',
            borderRadius: 28,
            background: 'rgba(248, 250, 254, 0.88)',
            backdropFilter: 'blur(16px)',
            boxShadow: '0 24px 64px rgba(15,24,40,0.34)',
            border: '1px solid rgba(255,255,255,0.75)',
            fontFamily: FONT_UI,
          }}
        >
          <div
            style={{
              fontSize: 19,
              color: '#5C6B7A',
              marginBottom: 20,
              fontWeight: 600,
              display: 'flex',
              justifyContent: 'space-between',
            }}
          >
            <span>顾川</span>
            <span style={{ fontWeight: 400, opacity: 0.75 }}>17:12</span>
          </div>
          <ChatBubble
            side="left"
            who="guchuan"
            text="你好林屿，我是顾川。晴晴说这把伞是你的，怕弄丢让我亲手还你。"
            opacity={p1}
            translateY={(1 - p1) * 18}
          />
          {frame >= 78 && (
            <ChatBubble
              side="left"
              who="guchuan"
              text="她常说你这些年照顾她很多，真的很谢谢你。以后下雨天我会记得备伞，你不用总替她操心了，别太累。"
              opacity={p2}
              translateY={(1 - p2) * 18}
            />
          )}
        </div>
      </AbsoluteFill>
    );
  }

  // UI_18 (S22, 2:29-2:34): iOS frosted Lockscreen Todo Widget aligned cleanly on KEY_10 phone
  if (uiId === 'UI_18') {
    const fadeIn = interpolate(frame, [10, 32], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 48, pointerEvents: 'none' }}>
        <div
          style={{
            position: 'absolute',
            right: 258,
            bottom: 224,
            width: 390,
            padding: '20px 24px',
            borderRadius: 22,
            background: 'rgba(255, 255, 255, 0.78)',
            backdropFilter: 'blur(14px)',
            boxShadow: '0 10px 30px rgba(25,32,48,0.22)',
            border: '1px solid rgba(255,255,255,0.85)',
            fontFamily: FONT_UI,
            opacity: fadeIn,
            transform: 'perspective(900px) rotateX(22deg) rotateZ(-4deg)',
          }}
        >
          <div style={{ fontSize: 15, color: '#6E7A89', fontWeight: 600, marginBottom: 10 }}>
            备忘录 · 提醒事项
          </div>
          <div style={{ fontSize: 22, color: '#2B3A4E', lineHeight: 1.75, fontWeight: 500 }}>
            <div style={{ opacity: 0.75, textDecoration: 'line-through' }}>☑ 给晴晴买胃药</div>
            <div>☐ 温牛奶（无糖、不加冰）</div>
          </div>
        </div>
      </AbsoluteFill>
    );
  }

  // UI_19 (S23, 2:34-2:40): Polite reply + 3D flip-down closing onto table
  if (uiId === 'UI_19') {
    const pop = spring({ frame: Math.max(0, frame - 55), fps, config: { damping: 16 } });
    const flip = interpolate(frame, [142, 168], [0, 86], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const fadeOut = interpolate(frame, [156, 174], [1, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });

    return (
      <AbsoluteFill
        style={{
          zIndex: 46,
          display: 'flex',
          alignItems: 'flex-end',
          justifyContent: 'flex-end',
          padding: '0 90px 84px 0',
          opacity: fadeOut,
          perspective: 1000,
        }}
      >
        <div
          style={{
            width: 520,
            padding: '22px 26px',
            borderRadius: 24,
            background: 'rgba(246, 245, 240, 0.92)',
            boxShadow: '0 20px 50px rgba(15,24,40,0.34)',
            transform: `rotateX(${flip}deg)`,
            transformOrigin: 'bottom center',
            fontFamily: FONT_UI,
          }}
        >
          <div style={{ fontSize: 17, color: '#707780', marginBottom: 14 }}>顾川</div>
          {frame >= 55 && (
            <ChatBubble
              side="right"
              who="linyu"
              text="好，辛苦你照顾她。"
              opacity={pop}
              translateY={(1 - pop) * 14}
            />
          )}
        </div>
      </AbsoluteFill>
    );
  }

  // UI_20 (S26, 2:56-3:03): Double "对方正在输入..." struggle -> fragile birthday message
  if (uiId === 'UI_20') {
    const isTyping1 = frame >= 6 && frame < 66;
    const isTyping2 = frame >= 90 && frame < 138;
    const header = isTyping1 || isTyping2 ? '对方正在输入...' : '晴子☀️';
    const msgFrame = 144;
    const pop = spring({ frame: Math.max(0, frame - msgFrame), fps, config: { damping: 16 } });
    const breathe = 1 + 0.008 * Math.sin(frame * 0.12);

    return (
      <AbsoluteFill style={{ zIndex: 46 }}>
        <PhoneShell headerTitle={header} timeText="17:42" scale={breathe}>
          <div style={{ textAlign: 'center', color: '#8E8D89', fontSize: 18, marginBottom: 22 }}>
            17:42
          </div>
          {frame < msgFrame && (
            <div
              style={{
                marginTop: 180,
                textAlign: 'center',
                color: '#7A828C',
                fontSize: 21,
                opacity: isTyping1 || isTyping2 ? 0.9 : 0.35,
              }}
            >
              {isTyping1 || isTyping2 ? '对方正在输入...' : '…'}
            </div>
          )}
          {frame >= msgFrame && (
            <ChatBubble
              side="left"
              who="suqing"
              text="阿屿你也在呀？刚才刚好顺路…你别多想，下周你生日我还是空出来了"
              opacity={pop}
              translateY={(1 - pop) * 18}
            />
          )}
        </PhoneShell>
      </AbsoluteFill>
    );
  }

  // UI_22 (S29, 3:16-3:20): Bright daylight Settings -> Toggle pin OFF -> Backspace 晴子☀️ -> 苏晴
  if (uiId === 'UI_22') {
    const toggleOffFrame = 14;
    const switchProg = interpolate(frame, [toggleOffFrame, toggleOffFrame + 10], [1, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    // Phase A (0..40): Chat details with Pin toggle turning gray
    // Phase B (42..120): Edit remark screen backspacing "晴子☀️" -> typing "苏晴"
    const inRemarkEdit = frame >= 42;
    let remarkText = '晴子☀️';
    if (frame >= 50 && frame < 58) remarkText = '晴子';
    else if (frame >= 58 && frame < 66) remarkText = '晴';
    else if (frame >= 66 && frame < 76) remarkText = '';
    else if (frame >= 76 && frame < 88) remarkText = '苏';
    else if (frame >= 88) remarkText = '苏晴';
    const donePressed = frame >= 104;

    return (
      <AbsoluteFill style={{ zIndex: 48 }}>
        <PhoneShell
          headerTitle={inRemarkEdit ? '设置备注和标签' : '聊天信息'}
          timeText="21:05"
          theme="day"
          scale={1.03}
          reflectionOpacity={0.03}
        >
          {!inRemarkEdit ? (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 18, marginTop: 12 }}>
              <div
                style={{
                  background: '#FFFFFF',
                  borderRadius: 18,
                  padding: '22px 24px',
                  display: 'flex',
                  alignItems: 'center',
                  gap: 18,
                }}
              >
                <AvatarBadge who="suqing" size={64} />
                <span style={{ fontSize: 24, fontWeight: 600, color: '#222' }}>晴子☀️</span>
              </div>

              <div
                style={{
                  background: '#FFFFFF',
                  borderRadius: 18,
                  padding: '22px 26px',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                }}
              >
                <span style={{ fontSize: 23, color: '#222' }}>置顶聊天</span>
                <div
                  style={{
                    width: 72,
                    height: 40,
                    borderRadius: 999,
                    background: switchProg > 0.5 ? '#07C160' : '#D9D9D9',
                    padding: 4,
                    display: 'flex',
                    alignItems: 'center',
                  }}
                >
                  <div
                    style={{
                      width: 32,
                      height: 32,
                      borderRadius: '50%',
                      background: '#FFFFFF',
                      transform: `translateX(${switchProg * 32}px)`,
                      boxShadow: '0 2px 6px rgba(0,0,0,0.2)',
                    }}
                  />
                </div>
              </div>

              <div
                style={{
                  background: '#FFFFFF',
                  borderRadius: 18,
                  padding: '22px 26px',
                  display: 'flex',
                  justifyContent: 'space-between',
                  color: '#222',
                  fontSize: 23,
                }}
              >
                <span>消息免打扰</span>
                <span style={{ color: '#999' }}>›</span>
              </div>
            </div>
          ) : (
            <div style={{ marginTop: 26 }}>
              <div style={{ fontSize: 19, color: '#7D7D7D', marginBottom: 14 }}>备注名</div>
              <div
                style={{
                  background: '#FFFFFF',
                  borderRadius: 16,
                  padding: '22px 24px',
                  fontSize: 28,
                  fontWeight: 500,
                  color: '#1C1C1C',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                  border: '2px solid rgba(7,193,96,0.35)',
                }}
              >
                <span>
                  {remarkText}
                  {!donePressed && (
                    <span
                      style={{
                        display: 'inline-block',
                        width: 2.5,
                        height: 28,
                        background: '#07C160',
                        marginLeft: 3,
                        verticalAlign: 'middle',
                      }}
                    />
                  )}
                </span>
              </div>
              <div style={{ marginTop: 34, display: 'flex', justifyContent: 'flex-end' }}>
                <div
                  style={{
                    padding: '14px 36px',
                    borderRadius: 12,
                    background: donePressed ? '#059B4D' : '#07C160',
                    color: '#FFFFFF',
                    fontSize: 22,
                    fontWeight: 600,
                    transform: donePressed ? 'scale(0.95)' : 'scale(1)',
                  }}
                >
                  完成
                </div>
              </div>
            </div>
          )}
        </PhoneShell>
      </AbsoluteFill>
    );
  }

  // UI_25 (S36, 3:57-4:06): Final farewell under renamed header "苏晴" -> calm un-retracted reply -> lock cut
  if (uiId === 'UI_25') {
    const replyText = '当然啦。以后要一直开心，苏晴。';
    const typeStart = 96;
    const sendFrame = 198;
    const lockFrame = 258;
    const chars = Math.floor(
      interpolate(frame, [typeStart, sendFrame - 10], [0, replyText.length], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    );
    const sent = frame >= sendFrame;
    const pop = spring({ frame: Math.max(0, frame - sendFrame), fps, config: { damping: 16 } });
    const locked = frame >= lockFrame;

    return (
      <AbsoluteFill style={{ zIndex: 48 }}>
        {locked ? (
          <AbsoluteFill style={{ background: '#0B0E14' }} />
        ) : (
          <PhoneShell headerTitle="苏晴" timeText="22:14" theme="day" scale={1.03}>
            <div style={{ textAlign: 'center', color: '#8E8D89', fontSize: 17, marginBottom: 22 }}>
              22:14
            </div>
            <ChatBubble
              side="left"
              who="suqing"
              text="阿屿，谢谢你这六年一直都在。我们永远是最好的朋友，对不对？"
            />
            {sent && (
              <ChatBubble
                side="right"
                who="linyu"
                text={replyText}
                opacity={pop}
                translateY={(1 - pop) * 16}
              />
            )}
            <InputBar
              text={sent || frame < typeStart ? '' : replyText.slice(0, chars)}
              sendActive={!sent && chars === replyText.length}
              cursor={frame >= typeStart && !sent}
            />
          </PhoneShell>
        )}
      </AbsoluteFill>
    );
  }

  return null;
};
