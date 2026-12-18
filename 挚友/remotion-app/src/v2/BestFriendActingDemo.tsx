import React from 'react';
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame } from 'remotion';
import { ChibiActor } from './ChibiActor';
import { FirstPersonHandScene } from './FirstPersonHands';
import {
  BedroomRainWorld,
  CampusRunParallaxWorld,
  ConvenienceGlassWorld,
  MorningBusStop07World,
  RainCrosswalkWorld,
} from './IllustratedWorld';
import {
  ComicSpeechBubble,
  EraTagPill,
  HandDrawnWeChatRecallScene,
  KaraokeLyricsBar,
  TornDiaryStrip,
} from './StoryUI';

const FONT_HAND = '"Kaiti SC", "STKaiti", "PingFang SC", cursive, serif';

/** Cut 1 (0:00-0:06, 180f): Rainy night window — Lin Yu pushes round glasses & sighs */
const Cut1RainyWindow: React.FC = () => {
  const frame = useCurrentFrame();
  // Arm raises 36..80 to push silver glasses bridge, holds 80..108, lowers 108..140
  const rightShoulder = interpolate(frame, [28, 72, 108, 146], [-14, -118, -118, -18], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const rightElbow = interpolate(frame, [28, 72, 108, 146], [-8, -68, -68, -10], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const headTilt = interpolate(frame, [0, 48, 110, 165], [-7, -3, 2, 9], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const pupilY = interpolate(frame, [0, 50, 115, 160], [-3.5, -2, 1.5, 3.5], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const isSighing = frame >= 122;

  return (
    <AbsoluteFill>
      <BedroomRainWorld>
        <ChibiActor
          character="linyu"
          outfit="work"
          x={470}
          y={570}
          scale={2.45}
          frame={frame}
          isSeated
          headTilt={headTilt}
          pupilX={3.2}
          pupilY={pupilY}
          blush={0.55}
          eyeMode={isSighing ? 'sad' : 'normal'}
          mouthMode={isSighing ? 'sigh' : 'gentle'}
          rightShoulderAngle={rightShoulder}
          rightElbowAngle={rightElbow}
          leftShoulderAngle={22}
          leftElbowAngle={12}
          emotionBadge={frame >= 125 ? 'cloud' : 'none'}
        />
      </BedroomRainWorld>
      <TornDiaryStrip numberTag="No.2190" content="第 6 年深秋雨夜 · 07 号路灯还亮着" enterFrame={14} />
      <KaraokeLyricsBar text="想当星辰却像路灯  若爱一个人切忌爱得太深" startFrame={10} endFrame={176} />
    </AbsoluteFill>
  );
};

/** Cut 2 (0:06-0:14, 240f): Hand-drawn WeChat with Chibi avatars -> panic recall */
const Cut2WeChatRecall: React.FC = () => {
  return (
    <AbsoluteFill>
      <HandDrawnWeChatRecallScene durationFrames={240} />
      <KaraokeLyricsBar text="酒后传的讯息你别当真  我总感情用事忘了不可能" startFrame={8} endFrame={234} />
    </AbsoluteFill>
  );
};

/** Cut 3 (0:14-0:17, 90f): First-person animated hand turning scrapbook page */
const Cut3JournalFlip: React.FC = () => {
  return (
    <AbsoluteFill>
      <FirstPersonHandScene mode="flipJournal" durationFrames={90} />
      <KaraokeLyricsBar text="我们不讨论的关系很接近  却不是爱情" startFrame={6} endFrame={86} />
    </AbsoluteFill>
  );
};

/** Cut 4 (0:17-0:21, 120f): Campus golden corridor running cycle with speed lines & speech bubble */
const Cut4CampusRun: React.FC = () => {
  const frame = useCurrentFrame();
  const runPhase = frame * 0.42;
  const suqingX = interpolate(frame, [0, 120], [670, 740]);
  const linyuX = interpolate(frame, [0, 120], [990, 1080]);
  const armSwing = Math.sin(runPhase) * 44;

  return (
    <AbsoluteFill>
      <CampusRunParallaxWorld scrollSpeed={16}>
        {/* Su Qing chasing happily behind Lin Yu */}
        <ChibiActor
          character="suqing"
          outfit="college"
          x={suqingX}
          y={590}
          scale={1.82}
          frame={frame}
          bodyLean={10}
          headTilt={-4}
          walkPhase={runPhase + 0.8}
          isRunning
          leftShoulderAngle={armSwing}
          rightShoulderAngle={-armSwing - 28}
          eyeMode="happy"
          mouthMode="shout"
          blush={0.45}
          windStrength={2.2}
          emotionBadge="music"
        />
        {/* Lin Yu running ahead looking fondly back */}
        <ChibiActor
          character="linyu"
          outfit="college"
          x={linyuX}
          y={585}
          scale={1.85}
          frame={frame}
          bodyLean={8}
          headTilt={-6}
          walkPhase={runPhase}
          isRunning
          leftShoulderAngle={-armSwing}
          rightShoulderAngle={armSwing}
          pupilX={-3.5}
          eyeMode="happy"
          mouthMode="smile_open"
          blush={0.35}
          windStrength={2.2}
        />
      </CampusRunParallaxWorld>
      <EraTagPill label="六年前 · 2019 秋" />
      <ComicSpeechBubble text="阿屿等等我！" x={460} y={248} enterFrame={18} />
      <KaraokeLyricsBar text="拥有无数交集  要丢弃太可惜" startFrame={6} endFrame={116} />
    </AbsoluteFill>
  );
};

/** Cut 5 (0:21-0:25, 120f): Rainy crosswalk — 15° tilted clear umbrella & Su Qing wiping his cheek */
const Cut5RainUmbrella: React.FC = () => {
  const frame = useCurrentFrame();
  // Su Qing gently tiptoes up & dabs tissue rhythmically near Lin Yu's cheek
  const dabWave = Math.sin(frame * 0.24) * 14;
  const tiptoe = interpolate(frame, [12, 34], [0, -14], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const linyuBlush = interpolate(frame, [20, 60], [0.25, 0.72], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill>
      <RainCrosswalkWorld>
        {/* Lin Yu holding umbrella tilted 18° toward Su Qing, left shoulder visibly soaked! */}
        <ChibiActor
          character="linyu"
          outfit="work"
          x={820}
          y={575}
          scale={2.05}
          frame={frame}
          headTilt={5}
          pupilX={3.2}
          pupilY={1}
          blush={linyuBlush}
          eyeMode="normal"
          mouthMode="gentle"
          wetLeftShoulder
          rightShoulderAngle={-78}
          rightElbowAngle={-18}
          holdUmbrella="clear_star"
          umbrellaTilt={18}
          windStrength={1.6}
        />
        {/* Su Qing tiptoeing up dabbing raindrop off his cheek with white tissue */}
        <ChibiActor
          character="suqing"
          outfit="work"
          x={1085}
          y={590 + tiptoe}
          scale={1.95}
          facing={-1}
          frame={frame}
          headTilt={-6}
          pupilX={3}
          pupilY={-1}
          eyeMode="happy"
          mouthMode="gentle"
          blush={0.4}
          rightShoulderAngle={-102 + dabWave}
          rightElbowAngle={-24}
          holdTissue
          windStrength={1.6}
        />
      </RainCrosswalkWorld>
      <EraTagPill label="2024 秋 · 暴雨夜" />
      <KaraokeLyricsBar text="为什么太熟悉  反而变成距离" startFrame={6} endFrame={116} />
    </AbsoluteFill>
  );
};

/** Cut 6A (0:25-0:29, 120f): Outside convenience glass — Su Qing locks eyes & hand JERKS BACK! */
const Cut6AGlassFreeze: React.FC = () => {
  const frame = useCurrentFrame();
  // 0..42: Reaching warmly toward Gu Chuan's arm (-24 -> -78)
  // 46: SPOTS Lin Yu inside glass -> hand snaps back (-78 -> -18) in shock & guilt!
  const spotted = frame >= 46;
  const suqingArm = interpolate(frame, [0, 38, 46, 56, 120], [-24, -82, -82, -16, -16], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const suqingElbow = interpolate(frame, [0, 38, 46, 56], [-10, -28, -28, -42], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const suqingHead = interpolate(frame, [42, 54], [-8, 8], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const guHead = interpolate(frame, [52, 72], [6, 10], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill>
      <ConvenienceGlassWorld view="looking_out">
        {/* Gu Chuan politely holding wide dark-green umbrella */}
        <ChibiActor
          character="guchuan"
          outfit="work"
          x={1165}
          y={540}
          scale={2.25}
          facing={-1}
          frame={frame}
          headTilt={guHead}
          pupilX={3}
          pupilY={1}
          eyeMode="normal"
          mouthMode={spotted ? 'sad_line' : 'gentle'}
          blush={0.1}
          rightShoulderAngle={-74}
          rightElbowAngle={-16}
          holdUmbrella="green_wide"
          umbrellaTilt={-6}
        />
        {/* Su Qing reaching -> freezing & pulling back half an inch in flustered guilt */}
        <ChibiActor
          character="suqing"
          outfit="work"
          x={840}
          y={585}
          scale={2.1}
          frame={frame}
          headTilt={suqingHead}
          pupilX={spotted ? -4.2 : 3.5}
          pupilY={spotted ? 1.5 : -2}
          eyeMode={spotted ? 'shock' : 'happy'}
          mouthMode={spotted ? 'o_shock' : 'smile_open'}
          blush={spotted ? 0.65 : 0.35}
          rightShoulderAngle={suqingArm}
          rightElbowAngle={suqingElbow}
          emotionBadge={frame >= 46 && frame < 76 ? 'bang' : frame >= 76 ? 'sweat' : 'none'}
        />
      </ConvenienceGlassWorld>
      <KaraokeLyricsBar text="我最不应该还害你受困" startFrame={10} endFrame={116} />
    </AbsoluteFill>
  );
};

/** Cut 6B (0:29-0:32, 90f): Inside rain glass — Lin Yu softens & raises right arm in warm farewell wave! */
const Cut6BGlassWave: React.FC = () => {
  const frame = useCurrentFrame();
  // 0..24: quiet aching clarity -> 24..56: arm rises smoothly -> 56..90: warm liberating back-and-forth wave!
  const armBase = interpolate(frame, [16, 48], [-14, -138], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const waveOsc = frame >= 46 ? Math.sin((frame - 46) * 0.35) * 20 : 0;
  const elbow = interpolate(frame, [16, 48], [-8, -22], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const headTilt = interpolate(frame, [0, 34, 60], [8, 0, -5], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const released = frame >= 34;

  return (
    <AbsoluteFill>
      <ConvenienceGlassWorld view="looking_in">
        <ChibiActor
          character="linyu"
          outfit="work"
          x={960}
          y={585}
          scale={2.75}
          frame={frame}
          isSeated
          headTilt={headTilt}
          eyeMode={released ? 'happy' : 'teary'}
          tearProgress={frame < 34 ? frame / 40 : 0}
          mouthMode={released ? 'smile_open' : 'sad_line'}
          blush={0.32}
          rightShoulderAngle={armBase + waveOsc}
          rightElbowAngle={elbow}
          leftShoulderAngle={18}
          emotionBadge={frame >= 48 ? 'sparkle' : 'none'}
        />
      </ConvenienceGlassWorld>
      <KaraokeLyricsBar text="进退不得" startFrame={8} endFrame={84} />
    </AbsoluteFill>
  );
};

/** Cut 7 (0:32-0:38, 180f): Hands taping keepsake box & writing note (120f) -> peeling star sticker (60f) */
const Cut7LettingGoHands: React.FC = () => {
  return (
    <AbsoluteFill>
      <Sequence from={0} durationInFrames={120}>
        <FirstPersonHandScene mode="packAndTape" durationFrames={120} />
        <TornDiaryStrip numberTag="松手仪式" content="把六年旧物好好收进盒子里" enterFrame={8} />
      </Sequence>
      <Sequence from={120} durationInFrames={60}>
        <FirstPersonHandScene mode="peelStar" durationFrames={60} />
      </Sequence>
    </AbsoluteFill>
  );
};

/** Cut 8 (0:38-0:45, 210f): Epilogue — Spring dawn 07 streetlamp clicks OFF -> Lin Yu looks up & laughs! */
const Cut8DawnLampOff: React.FC = () => {
  const frame = useCurrentFrame();
  const clickFrame = 72; // 2.4s in -> lamp clicks cleanly OFF!
  const lampLit = frame < clickFrame;

  // Walks briskly from x=620 -> x=1040 during 0..72, then stops smoothly at 1040!
  const walkX = interpolate(frame, [0, clickFrame], [620, 1040], {
    extrapolateRight: 'clamp',
  });
  const isWalking = frame < clickFrame;
  const walkPhase = isWalking ? frame * 0.28 : undefined;

  // After lamp clicks off: head tilts gracefully up toward morning star, radiant smile blooms!
  const headTilt = interpolate(frame, [clickFrame, clickFrame + 32], [0, -20], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const cameraTiltY = interpolate(frame, [clickFrame + 16, 175], [0, 88], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const titleOp = interpolate(frame, [115, 152], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fadeOut = interpolate(frame, [188, 210], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill>
      <MorningBusStop07World lampLit={lampLit} cameraTiltY={cameraTiltY}>
        <ChibiActor
          character="linyu"
          outfit="spring"
          x={walkX}
          y={605}
          scale={1.98}
          frame={frame}
          walkPhase={walkPhase}
          headTilt={headTilt}
          pupilX={1.5}
          pupilY={frame >= clickFrame ? -3.5 : 0}
          eyeMode={
            frame < clickFrame
              ? 'normal'
              : frame < clickFrame + 16
                ? 'shock'
                : 'happy'
          }
          mouthMode={frame >= clickFrame + 16 ? 'smile_open' : 'gentle'}
          blush={0.35}
          leftShoulderAngle={46}
          leftElbowAngle={-68}
          holdCoffee
          rightShoulderAngle={isWalking ? -Math.sin(frame * 0.28) * 20 : -16}
          emotionBadge={frame >= clickFrame + 20 ? 'sparkle' : 'none'}
          windStrength={2.0}
        />
      </MorningBusStop07World>

      {/* Crisp "咔嗒" comic sound pop right beside the extinguished bulb! */}
      {frame >= clickFrame && frame < clickFrame + 28 && (
        <ComicSpeechBubble text="咔嗒✦" x={760} y={195} enterFrame={clickFrame} />
      )}

      <EraTagPill label="四个月后 · 2026 初春清晨" />

      {/* Ending title overlay positioned cleanly in open right-center sunrise sky (zero lamp overlap!) */}
      <div
        style={{
          position: 'absolute',
          top: 64,
          left: 840,
          right: 120,
          textAlign: 'center',
          opacity: titleOp,
          transform: `translateY(${(1 - titleOp) * 16}px)`,
          pointerEvents: 'none',
          zIndex: 80,
        }}
      >
        <div
          style={{
            fontFamily: FONT_HAND,
            fontSize: 96,
            fontWeight: 700,
            color: '#382B26',
            letterSpacing: 16,
            textShadow: '0 4px 20px rgba(255,253,242,0.95)',
          }}
        >
          挚友
        </div>
        <div
          style={{
            marginTop: 12,
            fontFamily: FONT_HAND,
            fontSize: 29,
            color: '#4E3F37',
            letterSpacing: 3,
            textShadow: '0 2px 12px rgba(255,253,242,0.95)',
          }}
        >
          不再做守着街角的路灯，我要去往自己的清晨与星光。
        </div>
      </div>

      <AbsoluteFill style={{ background: '#0E121B', opacity: fadeOut, zIndex: 95 }} />
    </AbsoluteFill>
  );
};

/** 45-Second Full-Acting Showcase Reel (1350 frames @ 30fps) */
export const BestFriendActingDemo: React.FC = () => {
  return (
    <AbsoluteFill style={{ background: '#1C2233' }}>
      <Sequence from={0} durationInFrames={180} name="Cut1_RainyWindow_GlassesPush">
        <Cut1RainyWindow />
      </Sequence>
      <Sequence from={180} durationInFrames={240} name="Cut2_HandDrawnWeChat_Recall">
        <Cut2WeChatRecall />
      </Sequence>
      <Sequence from={420} durationInFrames={90} name="Cut3_Hands_JournalFlip">
        <Cut3JournalFlip />
      </Sequence>
      <Sequence from={510} durationInFrames={120} name="Cut4_Campus_RunningParallax">
        <Cut4CampusRun />
      </Sequence>
      <Sequence from={630} durationInFrames={120} name="Cut5_RainCrosswalk_TissueDab">
        <Cut5RainUmbrella />
      </Sequence>
      <Sequence from={750} durationInFrames={120} name="Cut6A_Glass_HandFreezePullback">
        <Cut6AGlassFreeze />
      </Sequence>
      <Sequence from={870} durationInFrames={90} name="Cut6B_Glass_WarmFarewellWave">
        <Cut6BGlassWave />
      </Sequence>
      <Sequence from={960} durationInFrames={180} name="Cut7_Hands_PackTapePeelStar">
        <Cut7LettingGoHands />
      </Sequence>
      <Sequence from={1140} durationInFrames={210} name="Cut8_SpringDawn_LampOffStar">
        <Cut8DawnLampOff />
      </Sequence>
    </AbsoluteFill>
  );
};
