// Composições gráficas em SVG (tons de cinza) usadas como "imagens" dos projetos demonstrativos.
// Leves, nítidas em qualquer tela e fáceis de trocar por fotos reais depois (veja o README).
export type ArtVariant = 'arch' | 'orbit' | 'monolith' | 'wave' | 'split' | 'grid' | 'site-a' | 'site-b' | 'site-c'

const bg: Record<ArtVariant, string> = {
  arch: '#e4e3df', orbit: '#2a2a2c', monolith: '#cfcdc8', wave: '#efeeeb', split: '#3a3a3d', grid: '#dcdbd7',
  'site-a': '#e6e5e1', 'site-b': '#d9d8d4', 'site-c': '#2c2c2e',
}

export default function ProjectArt({ variant, className = '' }: { variant: ArtVariant; className?: string }) {
  return (
    <svg viewBox="0 0 400 500" preserveAspectRatio="xMidYMid slice" className={`h-full w-full ${className}`} aria-hidden>
      <defs>
        <linearGradient id={`g-${variant}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ffffff" stopOpacity=".55" />
          <stop offset="1" stopColor="#ffffff" stopOpacity="0" />
        </linearGradient>
        <radialGradient id={`r-${variant}`} cx=".3" cy=".25" r=".9">
          <stop offset="0" stopColor="#ffffff" stopOpacity=".35" />
          <stop offset="1" stopColor="#000000" stopOpacity=".18" />
        </radialGradient>
      </defs>
      <rect width="400" height="500" fill={bg[variant]} />
      {variant === 'arch' && (
        <g>
          <path d="M70 500V250a130 130 0 0 1 260 0v250Z" fill="#57565a" />
          <path d="M120 500V265a80 80 0 0 1 160 0v235Z" fill="#8f8e8a" />
          <path d="M160 500V280a40 40 0 0 1 80 0v220Z" fill="#e4e3df" />
          <circle cx="300" cy="110" r="28" fill="#1c1c1d" />
        </g>
      )}
      {variant === 'orbit' && (
        <g fill="none" stroke="#d6d5d1">
          {[40, 80, 120, 160, 200].map((r, i) => <circle key={r} cx="200" cy="250" r={r} strokeOpacity={0.15 + i * 0.12} />)}
          <circle cx="200" cy="250" r="64" fill="#f2f1ee" stroke="none" />
          <circle cx="320" cy="170" r="12" fill="#f2f1ee" stroke="none" />
          <circle cx="104" cy="374" r="6" fill="#9a9994" stroke="none" />
        </g>
      )}
      {variant === 'monolith' && (
        <g>
          <rect x="60" y="120" width="90" height="380" fill="#57565a" />
          <rect x="160" y="60" width="90" height="440" fill="#1c1c1d" />
          <rect x="260" y="190" width="90" height="310" fill="#8f8e8a" />
          <rect x="160" y="60" width="90" height="440" fill={`url(#g-${variant})`} />
          <line x1="0" y1="420" x2="400" y2="420" stroke="#f7f7f5" strokeOpacity=".5" />
        </g>
      )}
      {variant === 'wave' && (
        <g fill="none" strokeWidth="14" strokeLinecap="round">
          {Array.from({ length: 9 }).map((_, i) => (
            <path key={i} d={`M-20 ${120 + i * 36} C 80 ${70 + i * 36}, 160 ${180 + i * 36}, 240 ${120 + i * 36} S 380 ${80 + i * 36}, 430 ${130 + i * 36}`}
              stroke={i % 3 === 0 ? '#1c1c1d' : i % 3 === 1 ? '#8f8e8a' : '#c9c8c3'} />
          ))}
        </g>
      )}
      {variant === 'split' && (
        <g>
          <circle cx="200" cy="250" r="140" fill="#d6d5d1" />
          <path d="M200 110a140 140 0 0 1 0 280Z" fill="#1c1c1d" />
          <rect x="40" y="420" width="320" height="2" fill="#d6d5d1" opacity=".4" />
          <text x="300" y="470" fill="#d6d5d1" fontSize="14" letterSpacing="6" fontFamily="Inter Tight Variable, sans-serif">V/01</text>
        </g>
      )}
      {variant === 'grid' && (
        <g>
          {Array.from({ length: 5 }).map((_, row) =>
            Array.from({ length: 4 }).map((_, col) => {
              const r = 10 + ((row * 3 + col * 5) % 7) * 5
              return <circle key={`${row}-${col}`} cx={70 + col * 87} cy={70 + row * 90} r={r} fill={(row + col) % 3 === 0 ? '#1c1c1d' : '#8f8e8a'} />
            }),
          )}
        </g>
      )}
      {variant.startsWith('site-') && (
        <g>
          {/* janela de navegador */}
          <rect x="40" y="70" width="320" height="360" rx="14" fill={variant === 'site-c' ? '#3b3b3e' : '#fbfbfa'} />
          <rect x="40" y="70" width="320" height="34" rx="14" fill={variant === 'site-c' ? '#47474a' : '#efeeeb'} />
          {[62, 78, 94].map((cx) => <circle key={cx} cx={cx} cy="87" r="4.5" fill="#9a9994" />)}
          {variant === 'site-a' && (<>
            <rect x="64" y="140" width="140" height="16" rx="8" fill="#57565a" />
            <rect x="64" y="168" width="110" height="9" rx="4" fill="#cfcdc8" />
            <rect x="64" y="184" width="124" height="9" rx="4" fill="#cfcdc8" />
            <rect x="64" y="214" width="86" height="28" rx="14" fill="#1c1c1d" />
            <rect x="222" y="132" width="116" height="150" rx="10" fill="#b9b8b3" />
            <circle cx="280" cy="190" r="28" fill="#e6e5e1" />
            <rect x="64" y="310" width="274" height="96" rx="10" fill="#efeeeb" />
          </>)}
          {variant === 'site-b' && (<>
            <rect x="140" y="140" width="120" height="14" rx="7" fill="#57565a" />
            <rect x="120" y="166" width="160" height="9" rx="4" fill="#cfcdc8" />
            <rect x="140" y="182" width="120" height="9" rx="4" fill="#cfcdc8" />
            {[0, 1, 2].map((i) => <rect key={i} x="72" y={216 + i * 52} width="256" height="40" rx="10" fill="#efeeeb" stroke="#d6d5d1" />)}
            <rect x="150" y="380" width="100" height="26" rx="13" fill="#1c1c1d" />
          </>)}
          {variant === 'site-c' && (<>
            <rect x="64" y="134" width="150" height="16" rx="8" fill="#e6e5e1" />
            <rect x="64" y="162" width="170" height="9" rx="4" fill="#7a797d" />
            <rect x="64" y="178" width="130" height="9" rx="4" fill="#7a797d" />
            <rect x="64" y="206" width="90" height="28" rx="14" fill="#f7f7f5" />
            <rect x="64" y="262" width="82" height="140" rx="12" fill="#57565a" />
            <rect x="158" y="262" width="82" height="140" rx="12" fill="#6b6a6e" />
            <rect x="252" y="262" width="82" height="140" rx="12" fill="#8f8e8a" />
          </>)}
        </g>
      )}
      <rect width="400" height="500" fill={`url(#r-${variant})`} style={{ mixBlendMode: 'soft-light' }} />
    </svg>
  )
}
