import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';

const STROKE = '#382B26';

function seeded(n: number): number {
  const x = Math.sin(n * 91.7 + 17.3) * 43758.5453;
  return x - Math.floor(x);
}

/** Animated vector rain lines matching the unified thick-outlined 2D aesthetic */
export const VectorRain: React.FC<{ count?: number; speed?: number; color?: string }> = ({
  count = 46,
  speed = 26,
  color = 'rgba(216, 232, 255, 0.52)',
}) => {
  const frame = useCurrentFrame();
  return (
    <g>
      {Array.from({ length: count }).map((_, i) => {
        const bx = seeded(i * 3 + 1) * 2120 - 100;
        const by = seeded(i * 3 + 2) * 1240;
        const len = 34 + seeded(i * 3 + 3) * 48;
        const y = ((by + frame * (speed * (0.75 + seeded(i) * 0.45))) % 1240) - 80;
        const x = bx - y * 0.16;
        return (
          <line
            key={i}
            x1={x}
            y1={y}
            x2={x - len * 0.16}
            y2={y + len}
            stroke={color}
            strokeWidth="3"
            strokeLinecap="round"
          />
        );
      })}
    </g>
  );
};

/** Scene 1 World: Cozy rainy-night bedroom window overlooking glowing 07 streetlamp */
export const BedroomRainWorld: React.FC<{ children?: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const curtainSway = Math.sin(frame * 0.06) * 8;
  const lampPulse = 0.86 + Math.sin(frame * 0.09) * 0.08;

  return (
    <AbsoluteFill>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        {/* Deep cozy slate-indigo bedroom wall */}
        <rect width="1920" height="1080" fill="#37405A" />

        {/* Large window opening showing rainy night city & solitary 07 streetlamp */}
        <rect x="660" y="70" width="1140" height="720" rx="10" fill="#232A40" stroke={STROKE} strokeWidth="8" />

        {/* Distant apartment silhouettes with warm lit windows */}
        <g opacity="0.92">
          <rect x="720" y="210" width="240" height="470" fill="#2D354F" stroke={STROKE} strokeWidth="4" />
          <rect x="1020" y="160" width="300" height="520" fill="#29314A" stroke={STROKE} strokeWidth="4" />
          <rect x="1420" y="240" width="320" height="440" fill="#303852" stroke={STROKE} strokeWidth="4" />
          {[
            [770, 290],
            [860, 390],
            [1120, 260],
            [1530, 340],
            [1620, 440],
          ].map(([wx, wy], i) => (
            <rect
              key={i}
              x={wx}
              y={wy}
              width="48"
              height="64"
              rx="4"
              fill="#F8D27C"
              stroke={STROKE}
              strokeWidth="3"
              opacity={0.78}
            />
          ))}
        </g>

        {/* Wet street + solitary 07 amber streetlamp glowing in rain */}
        <rect x="664" y="650" width="1132" height="136" fill="#1E2538" />
        {/* Amber light cone */}
        <polygon
          points="1355,442 1210,775 1500,775"
          fill="rgba(248, 206, 114, 0.24)"
          opacity={lampPulse}
        />
        {/* Lamp pole & lantern */}
        <line x1="1355" y1="435" x2="1355" y2="710" stroke="#181D2B" strokeWidth="10" />
        <ellipse cx="1355" cy="435" rx="22" ry="18" fill="#FFE084" stroke={STROKE} strokeWidth="3.5" />
        <text x="1370" y="618" fontSize="22" fill="#F6D07C" fontWeight="700" opacity="0.85">
          07
        </text>

        {/* Animated rain inside window bounds */}
        <clipPath id="winClip">
          <rect x="664" y="74" width="1132" height="712" />
        </clipPath>
        <g clipPath="url(#winClip)">
          <VectorRain count={42} speed={24} />
        </g>

        {/* Window mullions */}
        <line x1="1230" y1="70" x2="1230" y2="790" stroke={STROKE} strokeWidth="10" />
        <rect x="640" y="778" width="1180" height="36" rx="8" fill="#63554E" stroke={STROKE} strokeWidth="6" />

        {/* Soft swaying curtain on left of window */}
        <path
          d={`M 590 40 L 750 40 Q ${740 + curtainSway} 420 ${775 + curtainSway * 1.4} 810 L 580 810 Z`}
          fill="#626982"
          stroke={STROKE}
          strokeWidth="6"
        />

        {/* Cozy desk & warm small table lamp left */}
        <rect x="0" y="760" width="1920" height="320" fill="#8C6B50" stroke={STROKE} strokeWidth="7" />
        {/* Warm glow from desk lamp */}
        <circle cx="235" cy="590" r="240" fill="rgba(255, 214, 130, 0.16)" />
        <path d="M 190 760 L 210 600 L 250 560" fill="none" stroke={STROKE} strokeWidth="10" strokeLinecap="round" />
        <path d="M 190 570 L 295 570 L 270 515 L 215 515 Z" fill="#D4A66A" stroke={STROKE} strokeWidth="5" />
        <ellipse cx="242" cy="574" rx="22" ry="10" fill="#FFE69A" />

        {/* Foreground actor slot */}
        {children}
      </svg>
    </AbsoluteFill>
  );
};

/** Scene 3A World: Scrolling golden-autumn campus boulevard with anime speed lines & swaying ginkgo */
export const CampusRunParallaxWorld: React.FC<{
  scrollSpeed?: number;
  children?: React.ReactNode;
}> = ({ scrollSpeed = 14, children }) => {
  const frame = useCurrentFrame();
  const bgOffset = (frame * scrollSpeed * 0.5) % 960;
  const fgOffset = (frame * scrollSpeed) % 640;

  return (
    <AbsoluteFill>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        {/* Warm golden-peach autumn sky */}
        <defs>
          <linearGradient id="autumnSky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#FFE6B8" />
            <stop offset="65%" stopColor="#FFF5DF" />
            <stop offset="100%" stopColor="#F5DEB3" />
          </linearGradient>
        </defs>
        <rect width="1920" height="1080" fill="url(#autumnSky)" />

        {/* Parallax scrolling school building corridor / windows */}
        <g transform={`translate(${-bgOffset}, 0)`}>
          {[0, 960, 1920].map((ox) => (
            <g key={ox} transform={`translate(${ox}, 0)`}>
              <rect x="0" y="160" width="960" height="580" fill="#FBF3E4" stroke={STROKE} strokeWidth="5" />
              <rect x="0" y="610" width="960" height="130" fill="#C4DFD3" stroke={STROKE} strokeWidth="5" />
              {[120, 440, 740].map((wx, idx) => (
                <g key={idx}>
                  <rect x={wx} y="240" width="200" height="240" rx="8" fill="#DCEFF8" stroke={STROKE} strokeWidth="5" />
                  <line x1={wx + 100} y1="240" x2={wx + 100} y2="480" stroke={STROKE} strokeWidth="4" />
                  <line x1={wx} y1="360" x2={wx + 200} y2="360" stroke={STROKE} strokeWidth="4" />
                </g>
              ))}
              {/* Classroom sign */}
              <rect x="360" y="185" width="160" height="44" rx="8" fill="#465D82" stroke={STROKE} strokeWidth="4" />
              <text x="440" y="215" textAnchor="middle" fill="#FFFFFF" fontSize="22" fontWeight="700">
                视觉设计系
              </text>
            </g>
          ))}
        </g>

        {/* Ground pavement */}
        <rect x="0" y="740" width="1920" height="340" fill="#D9C1A3" stroke={STROKE} strokeWidth="6" />
        {/* Parallax pavement tiles */}
        <g transform={`translate(${-fgOffset}, 0)`}>
          {Array.from({ length: 12 }).map((_, i) => (
            <line
              key={i}
              x1={i * 220}
              y1="740"
              x2={i * 220 - 80}
              y2="1080"
              stroke="rgba(74,59,50,0.22)"
              strokeWidth="4"
            />
          ))}
        </g>

        {/* Anime horizontal white speed lines behind runners */}
        {Array.from({ length: 10 }).map((_, i) => {
          const sx = ((1920 - ((frame * 52 + i * 260) % 2400)) + 2400) % 2400 - 200;
          const sy = 500 + (i % 5) * 72;
          return (
            <line
              key={i}
              x1={sx}
              y1={sy}
              x2={sx + 220 + (i % 3) * 80}
              y2={sy}
              stroke="rgba(255,255,255,0.82)"
              strokeWidth="6"
              strokeLinecap="round"
            />
          );
        })}

        {/* Actors */}
        {children}

        {/* Foreground swirling golden ginkgo leaves */}
        {Array.from({ length: 16 }).map((_, i) => {
          const lx = ((1920 - ((frame * (10 + (i % 4) * 3) + i * 170) % 2200)) + 2200) % 2200 - 100;
          const ly = 110 + seeded(i * 5) * 680 + Math.sin(frame * 0.1 + i) * 28;
          const rot = (frame * 5 + i * 47) % 360;
          return (
            <g key={i} transform={`translate(${lx}, ${ly}) rotate(${rot})`}>
              <path
                d="M 0 12 C -16 0 -18 -16 -3 -18 C -1 -12 1 -12 3 -18 C 18 -16 16 0 0 12 Z"
                fill="#F7C95B"
                stroke={STROKE}
                strokeWidth="2.5"
              />
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

/** Scene 3B World: Rainy street crosswalk with wet amber reflections */
export const RainCrosswalkWorld: React.FC<{ children?: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        <rect width="1920" height="1080" fill="#313B54" />
        {/* Warm neighborhood storefronts in background */}
        <rect x="60" y="180" width="460" height="530" fill="#414B66" stroke={STROKE} strokeWidth="6" />
        <rect x="120" y="420" width="340" height="240" rx="8" fill="#F6CA74" stroke={STROKE} strokeWidth="5" opacity="0.82" />
        <rect x="1380" y="210" width="480" height="500" fill="#3B455E" stroke={STROKE} strokeWidth="6" />
        <rect x="1440" y="440" width="320" height="210" rx="8" fill="#EBBF6C" stroke={STROKE} strokeWidth="5" opacity="0.72" />

        {/* Streetlamp glow left & right */}
        <polygon points="560,260 400,760 720,760" fill="rgba(255,218,128,0.18)" />
        <line x1="560" y1="250" x2="560" y2="720" stroke="#222838" strokeWidth="14" />
        <ellipse cx="560" cy="245" rx="28" ry="20" fill="#FFE38A" stroke={STROKE} strokeWidth="4" />

        {/* Wet asphalt + zebra crossing */}
        <rect x="0" y="710" width="1920" height="370" fill="#262F45" stroke={STROKE} strokeWidth="6" />
        {[200, 480, 760, 1040, 1320, 1600].map((zx, i) => (
          <polygon
            key={i}
            points={`${zx},770 ${zx + 160},770 ${zx + 210},960 ${zx + 30},960`}
            fill="rgba(235, 240, 248, 0.45)"
          />
        ))}
        {/* Animated water puddle ripples */}
        {[340, 1480].map((px, i) => {
          const r = ((frame * 2.2 + i * 45) % 70) + 12;
          const op = 1 - r / 82;
          return (
            <ellipse
              key={i}
              cx={px}
              cy={930}
              rx={r * 1.4}
              ry={r * 0.38}
              fill="none"
              stroke="rgba(255, 224, 145, 0.55)"
              strokeWidth="3"
              opacity={op}
            />
          );
        })}

        {children}
        <VectorRain count={60} speed={30} />
      </svg>
    </AbsoluteFill>
  );
};

/** Scene 4 World: Convenience store glass divider (outside rainy eave vs dim cozy inside) */
export const ConvenienceGlassWorld: React.FC<{
  view: 'looking_out' | 'looking_in';
  children?: React.ReactNode;
}> = ({ view, children }) => {
  const frame = useCurrentFrame();
  const headlightX = ((frame * 16) % 2600) - 400;

  return (
    <AbsoluteFill>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        {view === 'looking_out' ? (
          <>
            {/* Dark rainy street seen through store window */}
            <rect width="1920" height="1080" fill="#2A334B" />
            {/* Warm distant street bokeh circles */}
            {[260, 540, 1420, 1690].map((bx, i) => (
              <circle
                key={i}
                cx={bx}
                cy={420 + (i % 2) * 80}
                r={36 + (i % 2) * 14}
                fill="#F7CD76"
                opacity="0.32"
              />
            ))}
            <rect x="0" y="760" width="1920" height="320" fill="#20283B" />
            {/* Green storefront banner header */}
            <rect x="0" y="0" width="1920" height="92" fill="#3B6E5C" stroke={STROKE} strokeWidth="6" />
            <text x="120" y="60" fill="#FFF8E8" fontSize="34" fontWeight="700" letterSpacing="4">
              星光 24h 便利店
            </text>
            {/* Actors outside under eave */}
            {children}
            {/* Window glass rain streaks & dark frame border */}
            <VectorRain count={48} speed={26} color="rgba(218, 234, 255, 0.44)" />
            <rect x="34" y="96" width="1852" height="840" fill="none" stroke="#222630" strokeWidth="18" />
            {/* Wooden indoor counter bottom */}
            <rect x="0" y="920" width="1920" height="160" fill="#8C694A" stroke={STROKE} strokeWidth="7" />
          </>
        ) : (
          <>
            {/* Looking slightly from outside into warm-dim convenience store at Lin Yu */}
            <defs>
              <radialGradient id="pendantGlow" cx="50%" cy="50%" r="50%">
                <stop offset="0%" stopColor="rgba(255,228,156,0.42)" />
                <stop offset="55%" stopColor="rgba(255,220,145,0.14)" />
                <stop offset="100%" stopColor="rgba(255,220,145,0)" />
              </radialGradient>
            </defs>
            <rect width="1920" height="1080" fill="#343D56" />
            {/* Warm beverage cooler left stocked with colorful cute bottles */}
            <rect x="80" y="160" width="340" height="720" rx="14" fill="#FFF5DE" stroke={STROKE} strokeWidth="6" />
            {[290, 430, 570, 710].map((sy, rowIdx) => (
              <g key={rowIdx}>
                <line x1="94" y1={sy} x2="406" y2={sy} stroke={STROKE} strokeWidth="4" />
                {[120, 174, 228, 282, 336].map((bx, colIdx) => {
                  const colors = ['#F7C57C', '#A9D6B5', '#F4A6A6', '#A5CBEF', '#FCE49B'];
                  return (
                    <rect
                      key={colIdx}
                      x={bx}
                      y={sy - 68}
                      width="34"
                      height="64"
                      rx="8"
                      fill={colors[(rowIdx + colIdx) % colors.length]}
                      stroke={STROKE}
                      strokeWidth="2.8"
                    />
                  );
                })}
              </g>
            ))}
            {/* Soft radial warm glow from pendant lamp */}
            <circle cx="960" cy="340" r="440" fill="url(#pendantGlow)" />
            {/* Hanging warm pendant lamp */}
            <line x1="960" y1="0" x2="960" y2="120" stroke={STROKE} strokeWidth="6" />
            <path d="M 880 175 L 1040 175 L 1000 115 L 920 115 Z" fill="#3D4657" stroke={STROKE} strokeWidth="5" />
            <ellipse cx="960" cy="180" rx="44" ry="14" fill="#FFE69A" />

            {/* Lin Yu behind rain glass */}
            {children}

            {/* Passing warm car headlight reflection gliding across glass */}
            <polygon
              points={`${headlightX},0 ${headlightX + 260},0 ${headlightX + 80},1080 ${headlightX - 180},1080`}
              fill="rgba(255, 228, 160, 0.14)"
            />
            <VectorRain count={36} speed={22} color="rgba(225, 238, 255, 0.36)" />
            <rect x="0" y="845" width="1920" height="235" fill="#7D5D42" stroke={STROKE} strokeWidth="7" />
          </>
        )}
      </svg>
    </AbsoluteFill>
  );
};

/** Scene 6 World: Early-spring sunrise bus stop 07 — lamp snaps OFF revealing twinkling morning star! */
export const MorningBusStop07World: React.FC<{
  lampLit: boolean;
  cameraTiltY?: number;
  children?: React.ReactNode;
}> = ({ lampLit, cameraTiltY = 0, children }) => {
  const frame = useCurrentFrame();
  const breeze = Math.sin(frame * 0.08) * 6;
  const starScale = lampLit ? 0.55 : 0.95 + Math.sin(frame * 0.18) * 0.28;

  return (
    <AbsoluteFill>
      <svg width="1920" height="1080" viewBox="0 0 1920 1080">
        <defs>
          <linearGradient id="dawnSky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#8EC5EC" />
            <stop offset="48%" stopColor="#FDE4C8" />
            <stop offset="100%" stopColor="#FFE9AE" />
          </linearGradient>
        </defs>
        <rect width="1920" height="1080" fill="url(#dawnSky)" />

        {/* Rising warm sunrise sun left-horizon */}
        <circle cx="380" cy="540" r="140" fill="rgba(255, 248, 212, 0.72)" />
        <circle cx="380" cy="540" r="76" fill="#FFFDF2" />

        {/* Gleaming Morning Star (启明星) high in clear blue dawn sky */}
        <g transform={`translate(1320, ${135 + cameraTiltY * 0.4}) scale(${starScale})`}>
          <path
            d="M 0 -30 Q 4 -4 30 0 Q 4 4 0 30 Q -4 4 -30 0 Q -4 -4 0 -30 Z"
            fill="#FFFDF5"
            stroke="#FFE590"
            strokeWidth="2"
          />
        </g>

        {/* World geometry shifted softly on tilt-up */}
        <g transform={`translate(0, ${cameraTiltY})`}>
          {/* Detailed cozy residential apartment building right */}
          <g>
            <rect x="1120" y="340" width="760" height="440" fill="#F2E3D4" stroke={STROKE} strokeWidth="5" />
            <rect x="1104" y="318" width="792" height="28" rx="6" fill="#C9987B" stroke={STROKE} strokeWidth="5" />
            {[405, 535].map((wy, r) =>
              [1190, 1340, 1490, 1640].map((wx, c) => (
                <g key={`${r}-${c}`}>
                  <rect
                    x={wx}
                    y={wy}
                    width="92"
                    height="92"
                    rx="6"
                    fill={(r + c) % 2 === 0 ? '#FFE8B6' : '#D9E8F2'}
                    stroke={STROKE}
                    strokeWidth="4"
                  />
                  <line x1={wx + 46} y1={wy} x2={wx + 46} y2={wy + 92} stroke={STROKE} strokeWidth="3" />
                  <line x1={wx} y1={wy + 46} x2={wx + 92} y2={wy + 46} stroke={STROKE} strokeWidth="3" />
                </g>
              ))
            )}
            {/* Cozy ground-floor shop awning */}
            <path d="M 1150 675 L 1840 675 L 1855 720 L 1135 720 Z" fill="#E6A178" stroke={STROKE} strokeWidth="4.5" />
          </g>

          {/* Spring green swaying plane trees with trunks & layered fluffy canopies */}
          <g transform={`translate(${breeze * 0.6}, 0)`}>
            <rect x="115" y="360" width="52" height="410" fill="#8C6B50" stroke={STROKE} strokeWidth="5" />
            <circle cx="95" cy="270" r="125" fill="#9BC67A" stroke={STROKE} strokeWidth="5" />
            <circle cx="220" cy="240" r="135" fill="#AED48B" stroke={STROKE} strokeWidth="5" />
            <circle cx="310" cy="315" r="95" fill="#BDDFA0" stroke={STROKE} strokeWidth="5" />
            <rect x="1780" y="340" width="58" height="430" fill="#8C6B50" stroke={STROKE} strokeWidth="5" />
            <circle cx="1715" cy="260" r="130" fill="#9BC67A" stroke={STROKE} strokeWidth="5" />
            <circle cx="1835" cy="215" r="145" fill="#AED48B" stroke={STROKE} strokeWidth="5" />
          </g>

          {/* Decorative wrought-iron street railing */}
          <line x1="0" y1="680" x2="1920" y2="680" stroke="#5A6370" strokeWidth="6" />
          {Array.from({ length: 24 }).map((_, i) => (
            <line key={i} x1={i * 84 + 20} y1="680" x2={i * 84 + 20} y2="760" stroke="#5A6370" strokeWidth="4" />
          ))}

          {/* Clean sunlit sidewalk & wooden bench */}
          <rect x="0" y="760" width="1920" height="320" fill="#DFCBB5" stroke={STROKE} strokeWidth="6" />
          <g transform="translate(170, 680)">
            <rect x="0" y="0" width="320" height="28" rx="6" fill="#C49363" stroke={STROKE} strokeWidth="4.5" />
            <rect x="0" y="40" width="320" height="28" rx="6" fill="#C49363" stroke={STROKE} strokeWidth="4.5" />
            <line x1="28" y1="68" x2="28" y2="122" stroke={STROKE} strokeWidth="8" />
            <line x1="292" y1="68" x2="292" y2="122" stroke={STROKE} strokeWidth="8" />
          </g>

          {/* Bus stop sign "梧桐三路" */}
          <g transform="translate(540, 480)">
            <line x1="0" y1="0" x2="0" y2="290" stroke={STROKE} strokeWidth="10" />
            <rect x="-72" y="-64" width="144" height="106" rx="18" fill="#FFFDF6" stroke={STROKE} strokeWidth="5" />
            <rect x="-72" y="-64" width="144" height="32" rx="10" fill="#6387A6" stroke={STROKE} strokeWidth="4" />
            <text x="0" y="14" textAnchor="middle" fill={STROKE} fontSize="26" fontWeight="700">
              梧桐三路
            </text>
          </g>

          {/* Vintage 07 Streetlamp Pole (snaps OFF cleanly when lampLit=false!) */}
          <g transform="translate(745, 205)">
            {lampLit && (
              <polygon points="-42,60 -230,580 150,580" fill="rgba(255, 224, 128, 0.34)" />
            )}
            <line x1="0" y1="0" x2="0" y2="570" stroke="#3B424D" strokeWidth="14" strokeLinecap="round" />
            <path d="M 0 18 Q -28 -36 -50 18" fill="none" stroke="#3B424D" strokeWidth="10" strokeLinecap="round" />
            {/* Lantern housing */}
            <path
              d="M -72 22 L -28 22 L -36 74 L -64 74 Z"
              fill={lampLit ? '#FFE588' : '#E8F0F8'}
              stroke={STROKE}
              strokeWidth="4.5"
            />
            {/* Pole number 07 */}
            <rect x="-18" y="365" width="36" height="32" rx="4" fill="#FFF7E4" stroke={STROKE} strokeWidth="3" />
            <text x="0" y="388" textAnchor="middle" fontSize="20" fontWeight="700" fill={STROKE}>
              07
            </text>
          </g>

          {/* Foreground character */}
          {children}
        </g>
      </svg>
    </AbsoluteFill>
  );
};
