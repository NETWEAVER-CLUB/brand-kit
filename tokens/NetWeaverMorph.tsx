import React from 'react';

export interface NetWeaverMorphProps {
  expanded?: boolean;
  variant?: 'dark' | 'light';
  width?: number;
  className?: string;
}

/**
 * Animated 1:1 morph component with bracket-synced shutter masking and spring physics,
 * transitioning cleanly between <🕷> (collapsed) and <NET🕷EAVER> (expanded).
 */
export const NetWeaverMorph: React.FC<NetWeaverMorphProps> = ({
  expanded = true,
  variant = 'dark',
  width = 480,
  className = '',
}) => {
  const height = Math.round((width * 200) / 720);
  const structural = variant === 'light' ? '#070e21' : '#ffffff';
  const blue = variant === 'light' ? '#1a54f0' : '#5a94ff';

  const clipId = React.useId();
  const bracketCurve = expanded
    ? '0.68s cubic-bezier(0.34, 1.28, 0.64, 1)'
    : '0.42s cubic-bezier(0.55, 0.06, 0.68, 0.19)';

  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 720 200"
      width={width}
      height={height}
      fill="none"
      className={className}
      aria-label={expanded ? 'NETWEAVER' : 'NetWeaver Mark'}
    >
      <defs>
        <clipPath id={clipId}>
          <rect
            x={expanded ? 54 : 237}
            y={0}
            width={expanded ? 612 : 128}
            height={200}
            style={{ transition: `x ${bracketCurve}, width ${bracketCurve}` }}
          />
        </clipPath>
      </defs>

      <g clipPath={`url(#${clipId})`}>
        <g
          style={{
            transform: expanded ? 'translateX(0px)' : 'translateX(32px)',
            transition: `transform ${bracketCurve}`,
          }}
        >
          <path d="M70 132 V60 H81 L106 112 V60 H116 V132 H105 L80 80 V132 Z" fill={structural} />
          <path d="M128 60 H172 V70 H138 V91 H166 V101 H138 V122 H172 V132 H128 Z" fill={structural} />
          <path d="M184 60 H232 V70 H213 V132 H203 V70 H184 Z" fill={structural} />
        </g>
        <g
          style={{
            transform: expanded ? 'translateX(0px)' : 'translateX(-32px)',
            transition: `transform ${bracketCurve}`,
          }}
        >
          <path d="M370 60 H414 V70 H380 V91 H408 V101 H380 V122 H414 V132 H370 Z" fill={structural} />
          <path fillRule="evenodd" d="M426 132 L442 60 H458 L474 132 H463 L459 113 H441 L437 132 Z M443 103 H457 L450 72 Z" fill={structural} />
          <path d="M486 60 H497 L510 118 L523 60 H534 L517 132 H503 Z" fill={structural} />
          <path d="M546 60 H590 V70 H556 V91 H584 V101 H556 V122 H590 V132 H546 Z" fill={structural} />
          <path fillRule="evenodd" d="M602 60 H638 L648 70 V91 L638 100 L650 132 H638 L627 102 H612 V132 H602 Z M612 70 V92 H634 L638 88 V74 L634 70 Z" fill={structural} />
        </g>
      </g>

      <g
        style={{
          transformOrigin: '301px 96px',
          transform: expanded ? 'scale(1)' : 'scale(0.97)',
          transition: 'transform 0.45s cubic-bezier(0.34, 1.56, 0.64, 1)',
        }}
      >
        <g transform="translate(181, 0)">
          <polygon points="74,36 65,44 65,78 95,96 65,114 65,148 74,156 74,120 105,96 74,72" fill={blue} />
          <polygon points="166,36 175,44 175,78 145,96 175,114 175,148 166,156 166,120 135,96 166,72" fill={blue} />
          <polygon points="82,38 91,38 91,68 158,118 158,154 149,154 149,124 82,74" fill={structural} />
          <polygon points="158,38 149,38 149,68 82,118 82,154 91,154 91,124 158,74" fill={structural} />
          <polygon points="82,38 82,34 103,13 103,26 91,38" fill={blue} />
          <polygon points="158,38 158,34 137,13 137,26 149,38" fill={blue} />
          <polygon points="82,154 82,158 103,179 103,166 91,154" fill={blue} />
          <polygon points="158,154 158,158 137,179 137,166 149,154" fill={blue} />
          <polygon points="116,92 104,76 104,52 111,42 111,73 120,86 120,92" fill={structural} />
          <polygon points="124,92 136,76 136,52 129,42 129,73 120,86 120,92" fill={structural} />
          <polygon points="111,51 120,48 129,51 129,57 120,54 111,57" fill={blue} />
          <polygon points="120,111 129,120 129,146 120,155 111,146 111,120" fill={blue} />
          <polygon points="114,98 100,115 100,151 114,165 117,158 107,148 107,118 120,105 133,118 133,148 123,158 126,165 140,151 140,115 126,98" fill={structural} />
        </g>
      </g>

      <polygon
        points="54,60 18,96 54,132 54,117 33,96 54,75"
        fill={structural}
        style={{
          transform: expanded ? 'translateX(0px)' : 'translateX(183px)',
          transition: `transform ${bracketCurve}`,
        }}
      />
      <polygon
        points="666,60 702,96 666,132 666,117 687,96 666,75"
        fill={structural}
        style={{
          transform: expanded ? 'translateX(0px)' : 'translateX(-301px)',
          transition: `transform ${bracketCurve}`,
        }}
      />
    </svg>
  );
};
