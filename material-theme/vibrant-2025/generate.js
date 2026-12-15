// 用官方算法库从种子色生成配色：npm install && npm run generate
// 换颜色改 SEED；换风格改 Scheme（SchemeVibrant / SchemeExpressive / SchemeTonalSpot）。
import { writeFileSync } from 'node:fs';
import { argbFromHex, Hct, hexFromArgb, MaterialDynamicColors, SchemeVibrant } from '@material/material-color-utilities';

const SEED = '#A332C3';
const SPEC = '2025';
const Scheme = SchemeVibrant;

const roles = new MaterialDynamicColors().allColors.filter(Boolean);
const camel = (s) => s.replace(/_(\w)/g, (_, c) => c.toUpperCase());

function scheme(dark) {
  const s = new Scheme(Hct.fromInt(argbFromHex(SEED)), dark, 0, SPEC, 'phone');
  if (s.specVersion !== SPEC) throw new Error(`${Scheme.name} 不支持 ${SPEC} 规范`);
  return Object.fromEntries(roles.map((r) => [camel(r.name), hexFromArgb(r.getArgb(s)).toUpperCase()]));
}

const light = scheme(false);
const dark = scheme(true);
writeFileSync('tokens.json', JSON.stringify({ seed: SEED, variant: 'vibrant', spec: SPEC, light, dark }, null, 2) + '\n');

const vars = (c, pad) =>
  Object.entries(c).map(([k, v]) => `${pad}--md-sys-color-${k.replace(/[A-Z]/g, (x) => '-' + x.toLowerCase())}: ${v};`).join('\n');
writeFileSync('tokens.css', `/* 由 generate.js 生成，不要手改 */
:root {
  color-scheme: light dark;
${vars(light, '  ')}
}

@media (prefers-color-scheme: dark) {
  :root {
${vars(dark, '    ')}
  }
}
`);

// Flutter 的 ColorScheme 没有 *Dim 强调色，background 系列已弃用，inverseOnSurface 叫 onInverseSurface。
const skip = new Set(['background', 'onBackground', 'primaryDim', 'secondaryDim', 'tertiaryDim', 'errorDim']);
const dart = (name, c) => `const ${name} = ColorScheme(
  brightness: Brightness.${name.startsWith('light') ? 'light' : 'dark'},
${Object.entries(c).filter(([k]) => !skip.has(k))
    .map(([k, v]) => `  ${k === 'inverseOnSurface' ? 'onInverseSurface' : k}: Color(0xFF${v.slice(1)}),`).join('\n')}
);
`;
writeFileSync('color_schemes.g.dart', `// 由 generate.js 生成，不要手改
import 'package:material_ui/material_ui.dart';

${dart('lightColorScheme', light)}
${dart('darkColorScheme', dark)}`);
