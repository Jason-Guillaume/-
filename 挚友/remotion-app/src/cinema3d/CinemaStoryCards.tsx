import React from 'react';
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';

const FONT_SANS =
  '"PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", system-ui, sans-serif';

export type CinemaCardId =
  | 'CHAT_PINNED'
  | 'CHAT_CONFESS_RECALL'
  | 'CHAT_REPLY'
  | 'CHAT_DRIFT'
  | 'CHAT_GUCHUAN'
  | 'CHAT_LINYU_OK'
  | 'CHAT_SUQING_TORN'
  | 'CHAT_UNPIN'
  | 'CHAT_FAREWELL';

export type CardPlacement = 'top-right' | 'top-left' | 'top-center' | 'bottom-center';

type AvatarRole = 'linyu' | 'suqing' | 'guchuan';

const AVATAR_META: Record<AvatarRole, { bg: string; fg: string; label: string }> = {
  linyu: { bg: '#EAE0C8', fg: '#3B2D23', label: '屿' },
  suqing: { bg: '#FFE5A1', fg: '#6B4616', label: '晴' },
  guchuan: { bg: '#C6D6E6', fg: '#1D2F45', label: '川' },
};

const HeroAvatar: React.FC<{ role: AvatarRole; size?: number }> = ({ role, size = 58 }) => {
  const m = AVATAR_META[role];
  return (
    <div
      style={{
        width: size,
        height: size,
        borderRadius: 14,
        background: m.bg,
        color: m.fg,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        fontFamily: FONT_SANS,
        fontWeight: 700,
        fontSize: Math.round(size * 0.48),
        flexShrink: 0,
        boxShadow: '0 4px 14px rgba(0,0,0,0.32)',
      }}
    >
      {m.label}
    </div>
  );
};

const HeroGlassCard: React.FC<{
  headerLeft: string;
  headerRight?: string;
  placement?: CardPlacement;
  width?: number;
  children: React.ReactNode;
}> = ({ headerLeft, headerRight, placement = 'top-right', width = 800, children }) => {
  const isBottom = placement === 'bottom-center';
  const justifyContent =
    placement === 'top-right'
      ? 'flex-end'
      : placement === 'top-left'
        ? 'flex-start'
        : 'center';

  const padding = isBottom
    ? '0 80px 128px'
    : placement === 'top-center'
      ? '42px 80px 0'
      : '74px 72px 0';

  return (
    <div
      style={{
        width: '100%',
        height: '100%',
        display: 'flex',
        alignItems: isBottom ? 'flex-end' : 'flex-start',
        justifyContent,
        padding,
        boxSizing: 'border-box',
      }}
    >
      <div
        style={{
          width,
          borderRadius: 28,
          background: 'rgba(11, 16, 28, 0.85)',
          backdropFilter: 'blur(22px)',
          border: '1.5px solid rgba(255, 255, 255, 0.22)',
          boxShadow: '0 30px 80px rgba(0, 0, 0, 0.64), inset 0 1px 0 rgba(255,255,255,0.14)',
          overflow: 'hidden',
          fontFamily: FONT_SANS,
        }}
      >
        {/* Pure diegetic WeChat header — zero narrator badges or commentary */}
        <div
          style={{
            padding: '18px 30px',
            background: 'rgba(255, 255, 255, 0.06)',
            borderBottom: '1px solid rgba(255, 255, 255, 0.12)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
            <div
              style={{
                width: 11,
                height: 11,
                borderRadius: 999,
                background: '#07C160',
                boxShadow: '0 0 10px rgba(7,193,96,0.8)',
              }}
            />
            <span style={{ fontSize: 28, fontWeight: 600, color: '#FFFFFF', letterSpacing: 0.5 }}>
              {headerLeft}
            </span>
          </div>
          {headerRight && (
            <span style={{ fontSize: 22, color: 'rgba(225, 232, 245, 0.72)' }}>{headerRight}</span>
          )}
        </div>

        <div style={{ padding: '26px 30px 28px' }}>{children}</div>
      </div>
    </div>
  );
};

const HeroBubbleRow: React.FC<{
  side: 'left' | 'right';
  role: AvatarRole;
  text: string;
  delayFrames?: number;
  highlightGold?: boolean;
  fontSize?: number;
}> = ({ side, role, text, delayFrames = 0, highlightGold = false, fontSize = 33 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame < delayFrames) return null;
  const pop = spring({ frame: frame - delayFrames, fps, config: { damping: 16, stiffness: 150 } });
  const isRight = side === 'right';

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: isRight ? 'row-reverse' : 'row',
        alignItems: 'flex-start',
        gap: 16,
        marginBottom: 16,
        opacity: pop,
        transform: `translateY(${(1 - pop) * 14}px)`,
      }}
    >
      <HeroAvatar role={role} size={58} />
      <div
        style={{
          maxWidth: 660,
          background: isRight ? '#95EC69' : '#FFFFFF',
          color: '#14161B',
          padding: '17px 24px',
          borderRadius: 20,
          fontSize,
          fontWeight: 600,
          lineHeight: 1.44,
          boxShadow: highlightGold
            ? '0 0 0 3px rgba(255, 214, 122, 0.85), 0 12px 28px rgba(0,0,0,0.38)'
            : '0 8px 22px rgba(0, 0, 0, 0.28)',
          wordBreak: 'break-word',
        }}
      >
        {text}
      </div>
    </div>
  );
};

const WeChatTimeStamp: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ display: 'flex', justifyContent: 'center', margin: '4px 0 16px' }}>
    <span
      style={{
        fontSize: 21,
        fontWeight: 500,
        color: 'rgba(220, 226, 238, 0.78)',
        background: 'rgba(255, 255, 255, 0.09)',
        borderRadius: 999,
        padding: '6px 20px',
        letterSpacing: 0.6,
      }}
    >
      {text}
    </span>
  </div>
);

/** Pure diegetic WeChat UI cards (760-880px / 31-36px) — zero narrator tags, zero plot commentary */
export const CinemaStoryCard: React.FC<{
  cardId: CinemaCardId;
  durationFrames: number;
  placement?: CardPlacement;
}> = ({ cardId, durationFrames, placement = 'top-right' }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const enter = spring({ frame, fps, config: { damping: 18, stiffness: 130 } });
  const exit = interpolate(
    frame,
    [Math.max(16, durationFrames - 18), durationFrames],
    [1, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  const wrapperStyle: React.CSSProperties = {
    zIndex: 52,
    pointerEvents: 'none',
    opacity: enter * exit,
    transform: `translateY(${(1 - enter) * 18}px)`,
  };

  // 1. Real WeChat pinned chat list row (Intro)
  if (cardId === 'CHAT_PINNED') {
    return (
      <AbsoluteFill style={wrapperStyle}>
        <HeroGlassCard headerLeft="微信" headerRight="23:47" placement={placement} width={780}>
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: 22,
              background: 'rgba(255, 255, 255, 0.09)',
              borderRadius: 20,
              padding: '22px 26px',
              border: '1px solid rgba(255, 255, 255, 0.14)',
            }}
          >
            <HeroAvatar role="suqing" size={72} />
            <div style={{ flex: 1 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                  <span style={{ fontSize: 34, fontWeight: 700, color: '#FFFDF7' }}>晴子☀️</span>
                  <span
                    style={{
                      fontSize: 18,
                      color: 'rgba(225, 232, 245, 0.72)',
                      background: 'rgba(255,255,255,0.12)',
                      borderRadius: 6,
                      padding: '2px 10px',
                    }}
                  >
                    置顶
                  </span>
                </div>
                <span style={{ fontSize: 22, color: 'rgba(225,232,244,0.70)' }}>21:14</span>
              </div>
              <div style={{ fontSize: 28, color: 'rgba(240, 244, 252, 0.88)', marginTop: 8 }}>
                今天加班有点晚，明天再聊呀~
              </div>
            </div>
          </div>
        </HeroGlassCard>
      </AbsoluteFill>
    );
  }

  // 2. Authentic typing -> send -> long-press recall menu -> recalled -> hurried cover-up message
  if (cardId === 'CHAT_CONFESS_RECALL') {
    const fullText = '其实这六年，我从来没只想当你最好的朋友。';
    const typeEnd = 48; // 1.6s
    const sendFrame = 56; // 1.86s
    const menuFrame = 178; // 5.9s
    const recallFrame = 198; // 6.6s -> 42.4s
    const jokeFrame = 240; // 8.0s -> 43.8s

    const chars = Math.floor(
      interpolate(frame, [4, typeEnd], [0, fullText.length], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    );
    const sent = frame >= sendFrame;
    const recalled = frame >= recallFrame;
    const shakeX =
      frame >= menuFrame - 6 && frame <= menuFrame + 10 ? Math.sin(frame * 4.2) * 8 : 0;

    return (
      <AbsoluteFill
        style={{ ...wrapperStyle, transform: `translate(${shakeX}px, ${(1 - enter) * 18}px)` }}
      >
        <HeroGlassCard headerLeft="晴子☀️" headerRight="23:47" placement={placement} width={790}>
          {!sent ? (
            <div
              style={{
                background: 'rgba(255, 255, 255, 0.10)',
                border: '1.5px solid rgba(149, 236, 105, 0.55)',
                borderRadius: 18,
                padding: '20px 26px',
                fontSize: 33,
                fontWeight: 600,
                color: '#FFFFFF',
                lineHeight: 1.48,
                minHeight: 102,
              }}
            >
              {fullText.slice(0, chars)}
              <span
                style={{
                  display: 'inline-block',
                  width: 3.5,
                  height: 32,
                  background: '#95EC69',
                  marginLeft: 4,
                  verticalAlign: 'text-bottom',
                }}
              />
            </div>
          ) : !recalled ? (
            <>
              {frame >= menuFrame && (
                <div style={{ display: 'flex', justifyContent: 'flex-end', marginBottom: 14, paddingRight: 74 }}>
                  <div
                    style={{
                      display: 'inline-flex',
                      gap: 26,
                      padding: '10px 24px',
                      borderRadius: 12,
                      background: '#262A34',
                      border: '1px solid rgba(255,255,255,0.18)',
                      fontSize: 23,
                      color: 'rgba(255,255,255,0.6)',
                      boxShadow: '0 10px 26px rgba(0,0,0,0.45)',
                    }}
                  >
                    <span>复制</span>
                    <span>转发</span>
                    <span style={{ color: '#FFE08A', fontWeight: 700 }}>撤回</span>
                  </div>
                </div>
              )}
              <HeroBubbleRow
                side="right"
                role="linyu"
                text={fullText}
                delayFrames={sendFrame}
                highlightGold={frame >= menuFrame}
                fontSize={33}
              />
            </>
          ) : (
            <>
              <WeChatTimeStamp text="你撤回了一条消息" />
              <HeroBubbleRow
                side="right"
                role="linyu"
                text="刚发错项目群了哈哈，晚安！"
                delayFrames={jokeFrame}
                fontSize={34}
              />
            </>
          )}
        </HeroGlassCard>
      </AbsoluteFill>
    );
  }

  // 3. Authentic warm reply (LEFT dark window in V02)
  if (cardId === 'CHAT_REPLY') {
    return (
      <AbsoluteFill style={wrapperStyle}>
        <HeroGlassCard headerLeft="晴子☀️" headerRight="23:48" placement={placement} width={790}>
          <WeChatTimeStamp text="你撤回了一条消息" />
          <HeroBubbleRow
            side="left"
            role="suqing"
            text="哈哈少喝点！早点睡呀阿屿，明早降温记得穿外套~"
            delayFrames={10}
            fontSize={33}
          />
          {frame >= 42 && (
            <div
              style={{
                display: 'flex',
                alignItems: 'center',
                paddingLeft: 74,
                marginTop: -2,
                opacity: spring({ frame: frame - 42, fps, config: { damping: 16 } }),
              }}
            >
              <span
                style={{
                  fontSize: 25,
                  fontWeight: 500,
                  color: '#FFF4DA',
                  background: 'rgba(255,255,255,0.12)',
                  border: '1px solid rgba(255,255,255,0.20)',
                  padding: '8px 20px',
                  borderRadius: 16,
                }}
              >
                🐱 晚安
              </span>
            </div>
          )}
        </HeroGlassCard>
      </AbsoluteFill>
    );
  }

  // 4. Stretched real timestamps (昨天 18:20 -> 今天 00:15) — silence speaks for itself
  if (cardId === 'CHAT_DRIFT') {
    return (
      <AbsoluteFill style={wrapperStyle}>
        <HeroGlassCard headerLeft="晴子☀️" placement={placement} width={800}>
          <WeChatTimeStamp text="昨天 18:20" />
          <HeroBubbleRow
            side="right"
            role="linyu"
            text="降温了，下班要接你吗？"
            delayFrames={4}
            fontSize={32}
          />
          <WeChatTimeStamp text="今天 00:15" />
          <HeroBubbleRow
            side="left"
            role="suqing"
            text="刚忙完不好意思呀！这周有事改天聚~"
            delayFrames={24}
            fontSize={32}
          />
        </HeroGlassCard>
      </AbsoluteFill>
    );
  }

  // 5. Gu Chuan's own words — zero narrator tags
  if (cardId === 'CHAT_GUCHUAN') {
    return (
      <AbsoluteFill style={wrapperStyle}>
        <HeroGlassCard headerLeft="顾川" placement={placement} width={860}>
          <HeroBubbleRow
            side="left"
            role="guchuan"
            text="你好林屿，我是顾川，晴晴的男朋友。这把伞她说怕弄丢，让我亲手还你。"
            delayFrames={6}
            fontSize={31}
          />
          <HeroBubbleRow
            side="left"
            role="guchuan"
            text="谢谢你这些年照顾她。以后下雨我来接，你别总替她操心太累了。"
            delayFrames={54}
            fontSize={31}
          />
        </HeroGlassCard>
      </AbsoluteFill>
    );
  }

  // 6. Lin Yu's single quiet reply — zero footnote commentary!
  if (cardId === 'CHAT_LINYU_OK') {
    return (
      <AbsoluteFill style={wrapperStyle}>
        <HeroGlassCard headerLeft="顾川" placement={placement} width={680}>
          <HeroBubbleRow
            side="right"
            role="linyu"
            text="好，辛苦你照顾她。"
            delayFrames={10}
            fontSize={36}
          />
        </HeroGlassCard>
      </AbsoluteFill>
    );
  }

  // 7. Real WeChat "对方正在输入..." flip -> anxious message
  if (cardId === 'CHAT_SUQING_TORN') {
    const typing = frame < 34;
    return (
      <AbsoluteFill style={wrapperStyle}>
        <HeroGlassCard
          headerLeft={typing ? '对方正在输入...' : '晴子☀️'}
          placement={placement}
          width={790}
        >
          {typing ? (
            <WeChatTimeStamp text="对方正在输入…" />
          ) : (
            <HeroBubbleRow
              side="left"
              role="suqing"
              text="阿屿你也在呀？刚才刚好顺路…你别多想，下周你生日我还是空出来了。"
              delayFrames={34}
              fontSize={32}
            />
          )}
        </HeroGlassCard>
      </AbsoluteFill>
    );
  }

  // 8. Pure WeChat settings action: 置顶聊天 toggle OFF + 备注名 晴子☀️ -> 苏晴
  if (cardId === 'CHAT_UNPIN') {
    const toggleOff = frame >= 36;
    const renamed = frame >= 86;
    const knobX = interpolate(frame, [30, 44], [38, 5], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });

    return (
      <AbsoluteFill style={wrapperStyle}>
        <HeroGlassCard headerLeft="聊天详情" placement={placement} width={720}>
          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              padding: '22px 26px',
              borderRadius: 18,
              background: 'rgba(255, 255, 255, 0.08)',
              marginBottom: 16,
            }}
          >
            <span style={{ fontSize: 31, fontWeight: 600, color: '#FFFFFF' }}>置顶聊天</span>
            <div
              style={{
                width: 82,
                height: 46,
                borderRadius: 999,
                background: toggleOff ? 'rgba(255,255,255,0.24)' : '#07C160',
                position: 'relative',
              }}
            >
              <div
                style={{
                  width: 36,
                  height: 36,
                  borderRadius: 999,
                  background: '#FFFFFF',
                  position: 'absolute',
                  top: 5,
                  left: knobX,
                  boxShadow: '0 2px 8px rgba(0,0,0,0.4)',
                }}
              />
            </div>
          </div>

          <div
            style={{
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              padding: '22px 26px',
              borderRadius: 18,
              background: 'rgba(255, 255, 255, 0.08)',
              border: renamed ? '1.5px solid rgba(255,222,150,0.48)' : '1px solid transparent',
            }}
          >
            <span style={{ fontSize: 30, color: 'rgba(232,238,248,0.88)' }}>备注名</span>
            <div style={{ display: 'flex', alignItems: 'center', gap: 16, fontSize: 34, fontWeight: 700 }}>
              <span
                style={{
                  color: renamed ? 'rgba(255,255,255,0.34)' : '#FFE49E',
                  textDecoration: renamed ? 'line-through' : 'none',
                }}
              >
                晴子☀️
              </span>
              <span style={{ color: 'rgba(255,255,255,0.48)' }}>→</span>
              <span style={{ color: renamed ? '#FFFFFF' : 'rgba(255,255,255,0.34)' }}>苏晴</span>
            </div>
          </div>
        </HeroGlassCard>
      </AbsoluteFill>
    );
  }

  // 9. Final farewell chat — header silently says "苏晴" (the missing ☀️ tells the whole story!)
  return (
    <AbsoluteFill style={wrapperStyle}>
      <HeroGlassCard headerLeft="苏晴" placement={placement} width={840}>
        <HeroBubbleRow
          side="left"
          role="suqing"
          text="阿屿，谢谢你这六年一直都在。我们永远是最好的朋友，对不对？"
          delayFrames={6}
          fontSize={31}
        />
        <HeroBubbleRow
          side="right"
          role="linyu"
          text="当然啦。以后要一直开心，苏晴。"
          delayFrames={54}
          fontSize={33}
        />
      </HeroGlassCard>
    </AbsoluteFill>
  );
};
