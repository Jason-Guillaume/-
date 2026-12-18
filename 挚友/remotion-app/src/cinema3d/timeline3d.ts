import type { CardPlacement, CinemaCardId } from './CinemaStoryCards';

/**
 * 《挚友 · 路灯熄灭在天亮之前》5:13.4 (313.4s / 9,402 frames @ 30fps)
 * V4 Forensic-Clean Master Cut:
 * - Zero baked-in AI subtitles (V07 framed 1.22x top-anchored to cleanly crop out "你考我了了吗")
 * - Zero gibberish tickets (V04 <= 6.2s) & zero out-of-character camera smiles (V03 <= 8.2s, V11 <= 7.4s)
 * - Zero black fade dips (true overlapping optical cross-dissolves throughout)
 * - Strict single-subtitle discipline (never stack prose story boxes on top of sung lyrics)
 * - 100% forward-only scene & lyric alignment (V08 @ 122.4s, V09 twist matched to umbrella wide shot, V17 forward-only)
 */

export interface LyricLine {
  startSec: number;
  endSec: number;
  text: string;
  emphasis?: boolean;
}

export type MoodGrade =
  | 'midnight-rain'
  | 'warm-memory'
  | 'golden-sunset'
  | 'storm-cold'
  | 'cafe-ache'
  | 'resolute-night'
  | 'climax-rain'
  | 'mirror-flash'
  | 'spring-dawn';

export interface EditSegment {
  id: string;
  act: string;
  startSec: number;
  endSec: number;
  videoId: string; // 'V01'..'V21'
  videoStartSec?: number; // trim start in source clip (default 0)
  playbackRate?: number; // smooth cinema slow-mo (0.46..0.94)
  cropScale?: number; // optional reframing zoom (e.g., 1.22 on V07 to crop out AI baked subtitle)
  cropOrigin?: string; // CSS transform-origin for cropScale (e.g., '50% 0%')
  mood: MoodGrade;
  fadeInFrames?: number;
  lightLeakIn?: 'warm-gold' | 'dawn-white' | null;
  memoryStamp?: string; // clean compact scene/year pill (never collides with faces or lyrics)
  memoryStampAlign?: 'left' | 'right';
  storyCard?: {
    cardId: CinemaCardId;
    offsetSec: number;
    durationSec: number;
    placement?: CardPlacement;
  };
  captionCard?: {
    offsetSec: number;
    durationSec: number;
    eyebrow?: string;
    title: string;
    subtitle?: string;
    footer?: string;
    style: 'opening' | 'note' | 'epilogue' | 'ending';
  };
  secondCaption?: {
    offsetSec: number;
    durationSec: number;
    eyebrow?: string;
    title: string;
    subtitle?: string;
    footer?: string;
    style: 'opening' | 'note' | 'epilogue' | 'ending';
  };
}

export const FPS = 30;
export const TOTAL_SECONDS = 313.4;
export const TOTAL_FRAMES = Math.round(TOTAL_SECONDS * FPS); // 9402

/** Exact ground-truth timestamps heard directly from Eric周兴哲 - 挚友.mp3 (320kbps, 05:13.36) */
export const LYRICS_5M13: LyricLine[] = [
  // Verse 1 (00:22.2 – 01:21.5)
  { startSec: 22.2, endSec: 28.6, text: '想当星辰 却像路灯' },
  { startSec: 29.0, endSec: 35.4, text: '若爱一个人 切忌爱得太深' },
  { startSec: 35.8, endSec: 42.0, text: '酒后传的讯息 你别当真' },
  { startSec: 42.4, endSec: 49.4, text: '我总感情用事 忘了不可能' },
  { startSec: 49.8, endSec: 55.6, text: '也委屈你 长期容忍' },
  { startSec: 56.0, endSec: 62.8, text: '但我们之间 该用什么相称' },
  { startSec: 63.2, endSec: 69.2, text: '难道非要 我爱其他的人' },
  { startSec: 69.6, endSec: 79.5, text: '你才心安理得 卸下了责任' },

  // Chorus 1 (01:21.5 – 02:20.5)
  { startSec: 81.5, endSec: 88.2, text: '我们不讨论的关系 很接近却不是爱情', emphasis: true },
  { startSec: 88.5, endSec: 95.5, text: '拥有无数交集 要丢弃太可惜' },
  { startSec: 96.0, endSec: 102.4, text: '我演的恨 真不诚恳' },
  { startSec: 102.8, endSec: 108.8, text: '你最清楚我是怎样的人' },
  { startSec: 109.2, endSec: 115.8, text: '没人不羡慕的关系 只是没结局的续集', emphasis: true },
  { startSec: 116.2, endSec: 122.0, text: '为什么太熟悉 反而变成距离' },
  { startSec: 122.4, endSec: 130.0, text: '触不到的恋人 化身挚友也像搪塞', emphasis: true },
  { startSec: 130.4, endSec: 140.5, text: '你明知道我不会等到 却放任我等', emphasis: true },

  // Verse 2 (02:32.0 – 03:00.0)
  { startSec: 152.0, endSec: 158.1, text: '你正全心 对待的人' },
  { startSec: 158.5, endSec: 165.0, text: '辗转找到我 劝我别再伤神' },
  { startSec: 165.4, endSec: 171.8, text: '其实我真 不想一一询问' },
  { startSec: 172.2, endSec: 179.5, text: '从此默不出声 是我的责任' },

  // Chorus 2 & Bridge (03:00.0 – 03:51.0)
  { startSec: 180.0, endSec: 186.8, text: '我们不说破的关系 很微妙却不是爱情', emphasis: true },
  { startSec: 187.2, endSec: 194.4, text: '容许这种维系 是我不够争气' },
  { startSec: 194.8, endSec: 201.4, text: '一再追问 何其愚笨' },
  { startSec: 201.8, endSec: 206.9, text: '我也清楚你是怎样的人' },
  { startSec: 207.2, endSec: 213.4, text: '荡气回肠 又能如何' },
  { startSec: 213.8, endSec: 220.2, text: '我最不应该 还害你受困', emphasis: true },
  { startSec: 220.5, endSec: 229.8, text: '进退不得', emphasis: true },

  // Final Chorus Part A — Stripped Piano + Raw Vocal (03:51.8 – 04:18.8)
  { startSec: 231.8, endSec: 238.4, text: '我们不讨论的关系 很接近却不是爱情', emphasis: true },
  { startSec: 238.8, endSec: 245.8, text: '拥有无数交集 要丢弃太可惜' },
  { startSec: 246.2, endSec: 252.6, text: '我演的恨 真不诚恳' },
  { startSec: 253.0, endSec: 258.6, text: '你最清楚我是怎样的人' },

  // Final Chorus Part B — Full Orchestral Climax Explosion (04:18.8 – 04:48.5)
  { startSec: 258.8, endSec: 265.8, text: '没人不羡慕的关系 只是没结局的续集', emphasis: true },
  { startSec: 266.2, endSec: 271.9, text: '为什么太熟悉 反而变成距离' },
  { startSec: 272.2, endSec: 279.8, text: '触不到的恋人 化身挚友也像搪塞', emphasis: true },
  { startSec: 280.2, endSec: 288.5, text: '你明知道我不会等到 却放任我等', emphasis: true },
];

/**
 * 24 forensic-clean, pure-cinema ("Show, Don't Tell") shots (0:00.0 -> 5:13.4).
 * Zero narrator commentary, zero explanatory captions, zero black dips, zero baked AI subtitles.
 */
export const EDITORIAL_TIMELINE: EditSegment[] = [
  // =========================================================================
  // 第一章 · 深夜雨（全程林屿卧室 0:00.0 – 1:21.5）
  // =========================================================================
  {
    id: 'C01', act: '第一章·雨夜窗景', startSec: 0.0, endSec: 16.0,
    videoId: 'V01', videoStartSec: 0.0, playbackRate: 0.58, mood: 'midnight-rain',
    fadeInFrames: 24,
    captionCard: {
      offsetSec: 1.4,
      durationSec: 6.4,
      title: '挚 友',
      subtitle: '路灯熄灭在天亮之前',
      style: 'opening',
    },
    storyCard: { cardId: 'CHAT_PINNED', offsetSec: 8.4, durationSec: 7.2, placement: 'top-right' },
  },
  {
    id: 'C02', act: '第一章·窗边思念', startSec: 16.0, endSec: 35.8,
    videoId: 'V02', videoStartSec: 0.0, playbackRate: 0.47, mood: 'midnight-rain',
    fadeInFrames: 16,
  },
  {
    // EXACTLY 35.8s ("酒后传的讯息 你别当真") -> 49.8s ("我总感情用事")! Trimmed <= 8.1s BEFORE AI smile!
    id: 'C03', act: '第一章·酒后撤回', startSec: 35.8, endSec: 49.8,
    videoId: 'V03', videoStartSec: 0.0, playbackRate: 0.55, mood: 'midnight-rain',
    fadeInFrames: 12,
    storyCard: { cardId: 'CHAT_CONFESS_RECALL', offsetSec: 0.0, durationSec: 13.8, placement: 'top-right' },
  },
  {
    // Same bedroom reverse-reaction: Su Qing's warm instant reply cleanly in LEFT dark window!
    id: 'C04', act: '第一章·温柔圆场', startSec: 49.8, endSec: 68.5,
    videoId: 'V02', videoStartSec: 0.4, playbackRate: 0.48, mood: 'midnight-rain',
    fadeInFrames: 14,
    storyCard: { cardId: 'CHAT_REPLY', offsetSec: 0.4, durationSec: 13.0, placement: 'top-left' },
  },
  {
    // Opening glowing keepsake box (strictly <= 6.1s BEFORE the AI gibberish English ticket close-up!)
    id: 'C05', act: '第一章·打开回忆盒', startSec: 68.5, endSec: 81.5,
    videoId: 'V04', videoStartSec: 0.0, playbackRate: 0.45, mood: 'warm-memory',
    fadeInFrames: 14,
  },

  // =========================================================================
  // 第二章 · 六年回忆（1:21.5 – 2:20.5，极简纯年份数字，让画面动作自己说话！）
  // =========================================================================
  {
    id: 'C06', act: '第二章·2020天台', startSec: 81.5, endSec: 96.0,
    videoId: 'V05', videoStartSec: 0.0, playbackRate: 0.64, mood: 'golden-sunset',
    fadeInFrames: 12, lightLeakIn: 'warm-gold',
    memoryStamp: '2020',
  },
  {
    id: 'C07', act: '第二章·2021共伞', startSec: 96.0, endSec: 109.2,
    videoId: 'V06', videoStartSec: 0.0, playbackRate: 0.70, mood: 'warm-memory',
    fadeInFrames: 14,
    memoryStamp: '2021',
  },
  {
    // Ends EXACTLY at 122.4s before "触不到的恋人"! cropScale 1.22 top-anchored 100% removes baked "你考我了了吗"!
    id: 'C08', act: '第二章·2023生日', startSec: 109.2, endSec: 122.4,
    videoId: 'V07', videoStartSec: 0.0, playbackRate: 0.70, mood: 'warm-memory',
    cropScale: 1.22, cropOrigin: '50% 0%',
    fadeInFrames: 14,
    memoryStamp: '2023',
  },
  {
    // Starts EXACTLY at 122.4s ("触不到的恋人") -> bus departs -> real timestamp gap CHAT_DRIFT!
    id: 'C09', act: '第二章·2024站牌渐远', startSec: 122.4, endSec: 140.5,
    videoId: 'V08', videoStartSec: 0.0, playbackRate: 0.52, mood: 'midnight-rain',
    fadeInFrames: 14,
    memoryStamp: '2024',
    storyCard: { cardId: 'CHAT_DRIFT', offsetSec: 8.6, durationSec: 9.0, placement: 'top-right' },
  },

  // =========================================================================
  // 第三章 · 回到现实（2:20.5 – 3:51.8，零旁白说教，纯凭眼神与真实微信流转！）
  // =========================================================================
  {
    // Pure visual piano interlude: cold blue rain + Gu Chuan shielding Su Qing under umbrella + Lin Yu's gaze!
    id: 'C10', act: '第三章·街头重逢', startSec: 140.5, endSec: 152.0,
    videoId: 'V09', videoStartSec: 0.0, playbackRate: 0.80, mood: 'storm-cold',
    fadeInFrames: 16,
    memoryStamp: '2025',
  },
  {
    // Drums enter right on 02:32.0! Pure WeChat messages bottom-center over café table -> BOTH faces 100% clear!
    id: 'C11', act: '第三章·咖啡馆对坐', startSec: 152.0, endSec: 165.4,
    videoId: 'V10', videoStartSec: 0.0, playbackRate: 0.68, mood: 'cafe-ache',
    fadeInFrames: 12,
    storyCard: { cardId: 'CHAT_GUCHUAN', offsetSec: 1.0, durationSec: 11.8, placement: 'bottom-center' },
  },
  {
    // Strictly trimmed <= 7.2s BEFORE the weird AI smile at 7.9s+! Single quiet reply, zero commentary!
    id: 'C12', act: '第三章·体面沉默', startSec: 165.4, endSec: 180.0,
    videoId: 'V11', videoStartSec: 0.0, playbackRate: 0.47, mood: 'cafe-ache',
    fadeInFrames: 12,
    storyCard: { cardId: 'CHAT_LINYU_OK', offsetSec: 2.2, durationSec: 11.2, placement: 'top-right' },
  },
  {
    id: 'C13', act: '第三章·窗内为难的她', startSec: 180.0, endSec: 194.8,
    videoId: 'V12', videoStartSec: 0.0, playbackRate: 0.62, mood: 'cafe-ache',
    fadeInFrames: 14,
    storyCard: { cardId: 'CHAT_SUQING_TORN', offsetSec: 2.6, durationSec: 11.4, placement: 'top-right' },
  },
  {
    id: 'C14', act: '第三章·窗外释然', startSec: 194.8, endSec: 207.8,
    videoId: 'V13', videoStartSec: 0.0, playbackRate: 0.71, mood: 'resolute-night',
    fadeInFrames: 14,
  },
  {
    id: 'C15', act: '第三章·决意放手', startSec: 207.8, endSec: 215.4,
    videoId: 'V14', videoStartSec: 0.0, playbackRate: 0.59, mood: 'resolute-night',
    fadeInFrames: 12,
  },
  {
    // ONE unbroken 16.4s shot: real unpin/rename UI -> handwritten paper note -> walking out door w/ umbrella & gift box!
    id: 'C16', act: '第三章·松绑封箱出门', startSec: 215.4, endSec: 231.8,
    videoId: 'V15', videoStartSec: 0.0, playbackRate: 0.57, mood: 'resolute-night',
    fadeInFrames: 12,
    storyCard: { cardId: 'CHAT_UNPIN', offsetSec: 0.6, durationSec: 7.0, placement: 'top-right' },
    captionCard: {
      offsetSec: 7.8,
      durationSec: 4.4,
      title: '祝你一直像星星一样亮。',
      subtitle: '—— 2019–2025',
      style: 'note',
    },
  },

  // =========================================================================
  // 第四章 · 07 号路灯（3:51.8 – 4:48.5，纯动作与情感爆发，零多余标注！）
  // =========================================================================
  {
    id: 'C17', act: '第四章·最后一份祝福', startSec: 231.8, endSec: 249.2,
    videoId: 'V16', videoStartSec: 0.0, playbackRate: 0.54, mood: 'climax-rain',
    fadeInFrames: 12, lightLeakIn: 'warm-gold',
  },
  {
    // V17 Forward Part 1 (0.0s -> 5.4s): Su Qing waves and steps under Gu Chuan's umbrella -> builds into 04:18.8 drum drop!
    id: 'C18', act: '第四章·走向他的伞下', startSec: 249.2, endSec: 258.8,
    videoId: 'V17', videoStartSec: 0.0, playbackRate: 0.54, mood: 'climax-rain',
    fadeInFrames: 12,
  },
  {
    // Pure sepia film memory flash right on 04:18.8 full-orchestra explosion (zero explanatory label!)
    id: 'C18_FLASH', act: '第四章·高潮回忆闪回', startSec: 258.8, endSec: 265.8,
    videoId: 'V05', videoStartSec: 1.4, playbackRate: 0.85, mood: 'mirror-flash',
    fadeInFrames: 8, lightLeakIn: 'warm-gold',
  },
  {
    // V17 Forward Part 2 (5.4s -> 9.8s STRICTLY FORWARD!): Couple walks away + pure WeChat (header silently says "苏晴")
    id: 'C19', act: '第四章·体面道别', startSec: 265.8, endSec: 273.5,
    videoId: 'V17', videoStartSec: 5.4, playbackRate: 0.53, mood: 'climax-rain',
    fadeInFrames: 10,
    storyCard: { cardId: 'CHAT_FAREWELL', offsetSec: 0.2, durationSec: 7.3, placement: 'bottom-center' },
  },
  {
    // Unbroken 15.0s tear climax behind silver glasses on final two lines!
    id: 'C20', act: '第四章·含泪释怀', startSec: 273.5, endSec: 288.5,
    videoId: 'V18', videoStartSec: 0.0, playbackRate: 0.62, mood: 'climax-rain',
    fadeInFrames: 14,
  },

  // =========================================================================
  // 第五章 · 尾声（4:48.5 – 5:13.4，纯影像留白：路灯熄灭 → 朝阳独行 → 望向晨星 → 片名落幕！）
  // =========================================================================
  {
    // Pure visual: Lamp 07 literally extinguishes in sakura sunrise; only minimal "半年后" date stamp!
    id: 'C21', act: '尾声·路灯熄灭', startSec: 288.5, endSec: 296.0,
    videoId: 'V19', videoStartSec: 0.0, playbackRate: 0.90, mood: 'spring-dawn',
    fadeInFrames: 22, lightLeakIn: 'dawn-white',
    memoryStamp: '半年后',
  },
  {
    // Pure visual breathing room: denim jacket, morning light, iced coffee, brisk peaceful stride!
    id: 'C22', act: '尾声·走出阴影', startSec: 296.0, endSec: 303.0,
    videoId: 'V20', videoStartSec: 0.0, playbackRate: 0.90, mood: 'spring-dawn',
    fadeInFrames: 16,
  },
  {
    // Pure visual: smiles calmly up at dawn star -> camera tilts onto clear morning sky -> clean closing title!
    id: 'C23', act: '尾声·奔赴星辰', startSec: 303.0, endSec: 313.4,
    videoId: 'V21', videoStartSec: 0.0, playbackRate: 0.90, mood: 'spring-dawn',
    fadeInFrames: 16,
    captionCard: {
      offsetSec: 4.8,
      durationSec: 5.4,
      title: '挚 友',
      subtitle: '路灯熄灭在天亮之前 · Best Friend',
      style: 'ending',
    },
  },
];
