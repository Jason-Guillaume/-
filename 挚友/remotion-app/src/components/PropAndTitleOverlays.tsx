import React from 'react';
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

const FONT_SERIF = '"Songti SC", "STSong", "Noto Serif SC", Georgia, serif';
const FONT_HAND = '"Kaiti SC", "STKaiti", "PingFang SC", cursive, serif';
const FONT_SANS = '"PingFang SC", "Hiragino Sans GB", "Noto Sans SC", system-ui, sans-serif';

/** Renders all 17 non-WeChat prop, date stamp, doodle, calendar, receipt, and title overlays */
export const PropAndTitleOverlay: React.FC<{ uiId: string; durationFrames: number }> = ({
  uiId,
  durationFrames,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // UI_01 (S01): Subtle weathered '07' streetlamp stencil & blurred bus stop sign
  if (uiId === 'UI_01') {
    const scale = interpolate(frame, [0, durationFrames], [1, 1.1]);
    return (
      <AbsoluteFill style={{ zIndex: 42, pointerEvents: 'none', transform: `scale(${scale})` }}>
        <div
          style={{
            position: 'absolute',
            left: 1418,
            top: 525,
            fontSize: 22,
            fontWeight: 700,
            color: 'rgba(246, 214, 150, 0.55)',
            fontFamily: FONT_SANS,
            letterSpacing: 2,
            textShadow: '0 0 8px rgba(246,198,103,0.45)',
          }}
        >
          07
        </div>
        <div
          style={{
            position: 'absolute',
            left: 1582,
            top: 558,
            fontSize: 16,
            color: 'rgba(235, 228, 214, 0.42)',
            fontFamily: FONT_SERIF,
            filter: 'blur(0.8px)',
          }}
        >
          梧桐三路
        </div>
      </AbsoluteFill>
    );
  }

  // UI_02 (S02): Desk journal cover "2019 – 2025" & plum wine "3% vol"
  if (uiId === 'UI_02') {
    const panX = interpolate(frame, [0, durationFrames], [-30, 20]);
    return (
      <AbsoluteFill style={{ zIndex: 42, pointerEvents: 'none', transform: `translateX(${panX}px)` }}>
        <div
          style={{
            position: 'absolute',
            left: 905,
            top: 515,
            fontFamily: FONT_HAND,
            fontSize: 34,
            color: '#3B302A',
            letterSpacing: 3,
            opacity: 0.85,
            transform: 'rotate(-3deg)',
          }}
        >
          2019 – 2025
        </div>
        <div
          style={{
            position: 'absolute',
            left: 446,
            top: 562,
            fontFamily: FONT_SANS,
            fontSize: 17,
            color: 'rgba(58, 72, 56, 0.78)',
            letterSpacing: 1,
            transform: 'rotate(-6deg)',
          }}
        >
          梅子微醺 3% vol
        </div>
      </AbsoluteFill>
    );
  }

  // UI_08 (S09): Ticket stub date & journal title before page-flip ginkgo burst
  if (uiId === 'UI_08') {
    const op = interpolate(frame, [10, 40, durationFrames - 28, durationFrames - 8], [0, 1, 1, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 44, pointerEvents: 'none', opacity: op }}>
        <div
          style={{
            position: 'absolute',
            left: 1120,
            top: 472,
            fontFamily: 'monospace',
            fontSize: 22,
            color: '#5C4838',
            letterSpacing: 2,
            transform: 'rotate(7deg)',
          }}
        >
          2019.10.12 · 20:30
        </div>
        {frame > 95 && (
          <div
            style={{
              position: 'absolute',
              left: 720,
              top: 486,
              fontFamily: FONT_HAND,
              fontSize: 46,
              color: '#5A4638',
              letterSpacing: 4,
              textShadow: '0 2px 12px rgba(255,243,214,0.85)',
            }}
          >
            最好的战友手册 ★
          </div>
        )}
      </AbsoluteFill>
    );
  }

  // UI_09 (S10): Vintage date stamp "2019.10" & white correction-pen "★ 不会丢！"
  if (uiId === 'UI_09') {
    const stampPop = spring({ frame: Math.max(0, frame - 24), fps, config: { damping: 13 } });
    const noteOp = interpolate(frame, [130, 165], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 44, pointerEvents: 'none' }}>
        <div
          style={{
            position: 'absolute',
            right: 92,
            bottom: 84,
            border: '3px solid rgba(200, 90, 72, 0.85)',
            borderRadius: 10,
            padding: '8px 22px',
            color: 'rgba(200, 90, 72, 0.92)',
            fontFamily: FONT_SERIF,
            fontSize: 30,
            fontWeight: 700,
            letterSpacing: 3,
            transform: `rotate(-6deg) scale(${0.8 + stampPop * 0.2})`,
            opacity: stampPop,
            background: 'rgba(255, 248, 236, 0.65)',
          }}
        >
          2019.10
        </div>
        <div
          style={{
            position: 'absolute',
            left: 880,
            top: 635,
            fontFamily: FONT_HAND,
            fontSize: 34,
            color: '#FFFDF8',
            textShadow: '0 2px 10px rgba(74,59,50,0.65)',
            opacity: noteOp,
            transform: 'rotate(-5deg)',
          }}
        >
          ★ 不会丢！
        </div>
      </AbsoluteFill>
    );
  }

  // UI_10 (S11): Marker handwritten "☺ 趁热喝" + date stamp "2020.07"
  if (uiId === 'UI_10') {
    const reveal = interpolate(frame, [45, 95], [0, 100], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 44, pointerEvents: 'none' }}>
        <div
          style={{
            position: 'absolute',
            left: 790,
            bottom: 248,
            padding: '8px 22px',
            borderRadius: 14,
            background: 'rgba(244, 231, 206, 0.88)',
            border: '1.5px solid rgba(74,59,50,0.25)',
            fontFamily: FONT_HAND,
            fontSize: 32,
            color: '#4A3B32',
            clipPath: `inset(0 ${100 - reveal}% 0 0)`,
            boxShadow: '0 6px 18px rgba(40,28,16,0.16)',
          }}
        >
          ☺ 趁热喝
        </div>
        <div
          style={{
            position: 'absolute',
            right: 92,
            bottom: 84,
            fontFamily: FONT_SERIF,
            fontSize: 28,
            color: 'rgba(255, 240, 214, 0.9)',
            letterSpacing: 3,
            textShadow: '0 2px 8px rgba(45,28,16,0.45)',
          }}
        >
          2020.07
        </div>
      </AbsoluteFill>
    );
  }

  // UI_11 (S12): Cute hand-drawn storm cloud -> warm sun doodle + "2021.12"
  if (uiId === 'UI_11') {
    const isSun = frame >= 120;
    const pop = spring({
      frame: isSun ? frame - 120 : Math.max(0, frame - 40),
      fps,
      config: { damping: 12 },
    });
    const shake = !isSun ? Math.sin(frame * 0.5) * 4 : 0;

    return (
      <AbsoluteFill style={{ zIndex: 44, pointerEvents: 'none' }}>
        <div
          style={{
            position: 'absolute',
            left: 690 + shake,
            top: 185,
            transform: `scale(${0.6 + pop * 0.45})`,
            opacity: pop,
          }}
        >
          {!isSun ? (
            <svg width="108" height="84" viewBox="0 0 108 84">
              <path
                d="M28 62 H80 C92 62 96 44 82 40 C82 22 58 14 46 28 C30 22 14 38 22 54 C24 59 26 62 28 62 Z"
                fill="#D4DCE8"
                stroke="#4A3B32"
                strokeWidth="3"
              />
              <path d="M44 66 L38 78 M62 66 L56 78" stroke="#6E8299" strokeWidth="3" strokeLinecap="round" />
            </svg>
          ) : (
            <svg width="108" height="108" viewBox="0 0 108 108">
              <circle cx="54" cy="54" r="24" fill="#FBE08A" stroke="#C88232" strokeWidth="3" />
              {Array.from({ length: 8 }).map((_, i) => (
                <line
                  key={i}
                  x1="54"
                  y1="14"
                  x2="54"
                  y2="24"
                  stroke="#F6C667"
                  strokeWidth="3.5"
                  strokeLinecap="round"
                  transform={`rotate(${i * 45} 54 54)`}
                />
              ))}
            </svg>
          )}
        </div>
        <div
          style={{
            position: 'absolute',
            right: 92,
            bottom: 84,
            fontFamily: FONT_SERIF,
            fontSize: 28,
            color: 'rgba(255, 245, 224, 0.9)',
            letterSpacing: 3,
            textShadow: '0 2px 8px rgba(30,25,35,0.5)',
          }}
        >
          2021.12
        </div>
      </AbsoluteFill>
    );
  }

  // UI_12 (S13): Scrapbook banter bubble + "一辈子的革命战友！"
  if (uiId === 'UI_12') {
    const p1 = spring({ frame: Math.max(0, frame - 35), fps, config: { damping: 14 } });
    const p2 = spring({ frame: Math.max(0, frame - 105), fps, config: { damping: 14 } });
    return (
      <AbsoluteFill style={{ zIndex: 44, pointerEvents: 'none' }}>
        <div
          style={{
            position: 'absolute',
            left: 165,
            top: 86,
            background: '#FFFDF7',
            border: '2.5px solid #4A3B32',
            borderRadius: 24,
            padding: '14px 28px',
            fontFamily: FONT_SANS,
            fontSize: 28,
            color: '#4A3B32',
            fontWeight: 600,
            transform: `rotate(-3deg) scale(${p1})`,
            boxShadow: '0 8px 22px rgba(74,59,50,0.16)',
          }}
        >
          “你俩干脆在一起得了！”
        </div>
        <div
          style={{
            position: 'absolute',
            right: 170,
            bottom: 92,
            background: 'rgba(251, 224, 138, 0.92)',
            border: '2px solid #4A3B32',
            borderRadius: 16,
            padding: '12px 26px',
            fontFamily: FONT_HAND,
            fontSize: 34,
            color: '#4A3B32',
            transform: `rotate(2.5deg) scale(${p2})`,
            boxShadow: '0 8px 22px rgba(74,59,50,0.16)',
          }}
        >
          一辈子的革命战友！ · 2022–2023
        </div>
      </AbsoluteFill>
    );
  }

  // UI_13 (S15): Blank journal page date "2025.09"
  if (uiId === 'UI_13') {
    const op = interpolate(frame, [115, 145], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 45, pointerEvents: 'none', opacity: op }}>
        <div
          style={{
            position: 'absolute',
            right: 265,
            top: 235,
            fontFamily: FONT_SERIF,
            fontSize: 32,
            color: '#5E5146',
            letterSpacing: 3,
          }}
        >
          2025.09
        </div>
      </AbsoluteFill>
    );
  }

  // UI_16 (S19): Glowing red LED pedestrian countdown 05 -> 04 -> 03
  if (uiId === 'UI_16') {
    const num = frame < 60 ? '05' : frame < 120 ? '04' : '03';
    return (
      <AbsoluteFill style={{ zIndex: 44, pointerEvents: 'none' }}>
        <div
          style={{
            position: 'absolute',
            right: 140,
            top: 112,
            width: 96,
            height: 96,
            borderRadius: 18,
            background: 'rgba(22, 24, 30, 0.85)',
            border: '2px solid rgba(255, 77, 79, 0.45)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            fontFamily: 'monospace',
            fontSize: 48,
            fontWeight: 700,
            color: '#FF4D4F',
            textShadow: '0 0 18px rgba(255, 77, 79, 0.95)',
            boxShadow: '0 0 36px rgba(255, 77, 79, 0.35)',
          }}
        >
          {num}
        </div>
      </AbsoluteFill>
    );
  }

  // UI_21 (S27): Subtle corner glimpse of Su Qing's contact label "阿屿（最靠谱）"
  if (uiId === 'UI_21') {
    const op = interpolate(frame, [75, 100, 155, 185], [0, 0.82, 0.82, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 44, pointerEvents: 'none', opacity: op }}>
        <div
          style={{
            position: 'absolute',
            left: 112,
            bottom: 120,
            padding: '12px 24px',
            borderRadius: 16,
            background: 'rgba(248, 250, 254, 0.78)',
            backdropFilter: 'blur(10px)',
            border: '1px solid rgba(255,255,255,0.65)',
            fontFamily: FONT_SANS,
            fontSize: 22,
            color: '#2B3A4E',
            boxShadow: '0 10px 28px rgba(10,18,32,0.28)',
          }}
        >
          备注：<strong>阿屿（最靠谱）</strong>
        </div>
      </AbsoluteFill>
    );
  }

  // UI_23 (S30): Loyalty card bottom text "满赠温牛奶一杯"
  if (uiId === 'UI_23') {
    const op = interpolate(frame, [68, 82, 108, 120], [0, 1, 1, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 46, pointerEvents: 'none', opacity: op }}>
        <div
          style={{
            position: 'absolute',
            left: 790,
            top: 660,
            padding: '6px 18px',
            borderRadius: 8,
            background: 'rgba(255, 248, 232, 0.92)',
            border: '1.5px dashed #A8845B',
            fontFamily: FONT_SERIF,
            fontSize: 24,
            color: '#6E4E2E',
            letterSpacing: 2,
          }}
        >
          ★ 满赠温牛奶一杯
        </div>
      </AbsoluteFill>
    );
  }

  // UI_24 (S31): Handwritten farewell sticky note reveal after tape seal
  if (uiId === 'UI_24') {
    const reveal = interpolate(frame, [28, 82], [0, 100], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const liftY = interpolate(frame, [85, durationFrames], [0, -140], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 46, pointerEvents: 'none', transform: `translateY(${liftY}px)` }}>
        <div
          style={{
            position: 'absolute',
            left: 1030,
            top: 325,
            width: 310,
            padding: '22px 24px',
            background: '#FFF4B8',
            border: '1px solid rgba(120,96,42,0.22)',
            boxShadow: '0 10px 26px rgba(45,35,20,0.18)',
            transform: 'rotate(4deg)',
            fontFamily: FONT_HAND,
            color: '#2B2B2B',
            clipPath: `inset(0 ${100 - reveal}% 0 0)`,
          }}
        >
          <div style={{ fontSize: 24, marginBottom: 8, letterSpacing: 2 }}>2019–2025</div>
          <div style={{ fontSize: 28, lineHeight: 1.45 }}>谢谢你陪我走过这一程。</div>
        </div>
      </AbsoluteFill>
    );
  }

  // UI_26 (S38): 0.5s (15-frame) glowing white star symbol on rooftop flash at 4:19 (frame 120..135)
  if (uiId === 'UI_26') {
    if (frame < 120 || frame > 135) return null;
    const scale = interpolate(frame, [120, 127, 135], [0.85, 1.12, 1]);
    return (
      <AbsoluteFill
        style={{
          zIndex: 52,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          pointerEvents: 'none',
        }}
      >
        <div
          style={{
            fontSize: 96,
            color: '#FFFDF5',
            transform: `scale(${scale}) rotate(-8deg)`,
            textShadow: '0 0 28px rgba(255,244,200,0.95)',
          }}
        >
          ★
        </div>
      </AbsoluteFill>
    );
  }

  // UI_27 (S39): Cross-season desk calendar flip 2025·11 -> 2026·01 -> 2026·03
  if (uiId === 'UI_27') {
    const label = frame < 110 ? '2025 · 11' : frame < 220 ? '2026 · 01' : '2026 · 03';
    const sub = frame < 110 ? '深秋' : frame < 220 ? '冬' : '初春';
    return (
      <AbsoluteFill style={{ zIndex: 45, pointerEvents: 'none' }}>
        <div
          style={{
            position: 'absolute',
            right: 112,
            bottom: 92,
            padding: '16px 28px',
            borderRadius: 14,
            background: 'rgba(255, 252, 245, 0.88)',
            border: '1.5px solid rgba(74,59,50,0.22)',
            boxShadow: '0 10px 26px rgba(35,30,25,0.16)',
            textAlign: 'center',
            fontFamily: FONT_SERIF,
            color: '#4A3B32',
          }}
        >
          <div style={{ fontSize: 16, opacity: 0.65, letterSpacing: 4, marginBottom: 4 }}>{sub}</div>
          <div style={{ fontSize: 30, fontWeight: 700, letterSpacing: 3 }}>{label}</div>
        </div>
      </AbsoluteFill>
    );
  }

  // UI_28 (S40): Minimalist morning oat latte receipt badge
  if (uiId === 'UI_28') {
    const slideY = interpolate(frame, [50, 72, 130, 152], [40, 0, 0, -28], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const op = interpolate(frame, [50, 72, 130, 152], [0, 0.9, 0.9, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 45, pointerEvents: 'none', opacity: op }}>
        <div
          style={{
            position: 'absolute',
            left: 96,
            bottom: 98,
            padding: '16px 28px',
            background: '#FFFDF7',
            borderTop: '3px dashed #B5A798',
            borderBottom: '3px dashed #B5A798',
            boxShadow: '0 10px 24px rgba(60,48,32,0.14)',
            transform: `translateY(${slideY}px) rotate(-1.5deg)`,
            fontFamily: FONT_SANS,
            color: '#4A3B32',
          }}
        >
          <div style={{ fontSize: 15, opacity: 0.6, marginBottom: 6 }}>星光便利 · 06:28</div>
          <div style={{ fontSize: 24, fontWeight: 600, letterSpacing: 1 }}>热燕麦拿铁 × 1</div>
        </div>
      </AbsoluteFill>
    );
  }

  // UI_29 (S41): Streetlamp '07' pole stencil echoing UI_01
  if (uiId === 'UI_29') {
    const fadeOut = interpolate(frame, [200, 290], [0.75, 0], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    return (
      <AbsoluteFill style={{ zIndex: 44, pointerEvents: 'none', opacity: fadeOut }}>
        <div
          style={{
            position: 'absolute',
            left: 846,
            top: 632,
            fontFamily: FONT_SANS,
            fontSize: 22,
            fontWeight: 700,
            color: '#4A3B32',
            background: 'rgba(255,248,234,0.65)',
            padding: '2px 8px',
            borderRadius: 4,
            letterSpacing: 2,
          }}
        >
          07
        </div>
      </AbsoluteFill>
    );
  }

  // UI_30 (S42): Cinema-grade ending title card + fade to black at 5:13
  if (uiId === 'UI_30') {
    const titleOp = interpolate(frame, [95, 145], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const subOp = interpolate(frame, [155, 205], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });
    const blackFade = interpolate(frame, [255, durationFrames], [0, 1], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    });

    return (
      <AbsoluteFill style={{ zIndex: 55, pointerEvents: 'none' }}>
        <div
          style={{
            position: 'absolute',
            top: 158,
            left: 0,
            right: 0,
            textAlign: 'center',
          }}
        >
          <div
            style={{
              fontFamily: FONT_HAND,
              fontSize: 108,
              color: '#3A322C',
              letterSpacing: 18,
              opacity: titleOp,
              transform: `translateY(${(1 - titleOp) * 18}px)`,
              textShadow: '0 4px 26px rgba(255, 250, 236, 0.95)',
            }}
          >
            挚友
          </div>
          <div
            style={{
              marginTop: 28,
              fontFamily: FONT_SERIF,
              fontSize: 28,
              color: '#50453D',
              letterSpacing: 5,
              opacity: subOp,
              transform: `translateY(${(1 - subOp) * 12}px)`,
              textShadow: '0 2px 14px rgba(255, 252, 244, 0.92)',
            }}
          >
            不再做守着街角的路灯，我要去往自己的清晨与星光。
          </div>
        </div>
        {/* Final gentle fade to black */}
        <AbsoluteFill style={{ background: '#0A0D12', opacity: blackFade }} />
      </AbsoluteFill>
    );
  }

  return null;
};
