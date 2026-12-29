# Sign transcription task
The PNG files P01...P15 in this folder show lines of a manuscript written partly in invented signs and numbers, partly in ordinary handwriting. Copy the SIGNS, one token per sign, exactly as they look. You are not told what the signs mean. Do not guess at a meaning, do not "correct" anything, do not use any other file or source.

Each PNG has three lines (or fewer). Each line is shown in two halves: `NNa` (left half, upper block) and `NNb` (right half, lower block). The halves overlap by a few signs in the middle: write the overlapping signs ONCE. Ignore parts of neighbouring lines at the top or bottom edge, dashes in the margin, and faint show-through from the back.

## Output
One line of text per manuscript line, in order: `P1 07: token token token ...`
Ordinary handwriting (letters, words, not signs): write `[clear]` for the whole stretch. Damaged or unsure sign: put `?` after the token (`13?`). A sign not in the list: `{short description}`. A struck-out sign: `{struck}`.

## Tokens
Numbers are written as numbers. Three-figure numbers beginning with 2 are ONE token (`208`, `211`, `206`, `232`); also other two-figure numbers written as one number (`55`, `59`, `44`, `77`, `26` ...). Roman numerals (`vj`, `vij`, `viij`, `ix`, `xx`) are ONE token.
Small two-figure signs, always one token each: `10` `12` `13` `16` `17` `40`. (17 has a 7 with a tail; 13 has a 3 with a tail. 10 looks like "io", 12 like "iz".) Single: `3` `6` `7`.
`1c` a 1 joined to a c · `5L` a 5/6-like sign with a loop and a wavy top
`=` two strokes · `///` three slanting strokes · `:.` three dots
`sq` small square · `sq.` square with a dot inside · `tri` triangle
`X` plain x · `X\` x whose first stroke starts with a hook, often like a capital lambda/N
`T` capital T-like · `Y` a y/v-shaped sign on a stem · `uq` u and q joined
`S/` s or 8 with a long slash through it · `8/` 8 with a slash or tick through its TOP only
`a-` small a (or "ta") with a bar through it · `ff-` double f crossed by a bar
`sl` one long s · `SS` two long s side by side
`mo` m and o joined · `n,` n with a tail below · `m,` m with a tail · `m_` heavy low m without tail
`ny` n and y joined, tail to the left · `an` a and n with tail · `ooo` three o's joined, with a line · `oo` two o's joined, no bar
`oo-` two o's with a bar THROUGH them · `xoo` open double o that begins like an x · `w_` w or flat double o with a bar ABOVE
`o` a small plain o · `o+` o with a plus/t on its right side · `o^+` o with a cross standing on top · `o=` o with one or two bars above it · `-o` o with a stroke before it · `th` o crossed by a bar (theta)
`phi/` a loop with a slash, like a slim phi or f · `phi@` a curled phi with loops · `f~` an f-like curl with a tail below
`HH` three uprights with a bar through · `H2` two uprights with a bar or two · `#p` double-barred double p (#-like, with tails) · `+=` one upright with two bars
`g` g or q-like with one tail · `q=` q whose tail is crossed by two bars · `4t` a 4 with a tail · `4X` a 4 with a loop, crossed twice
`14=` 14 with two bars under it · `3z` a small 3-like curl with a tail at letter height · `p|` a p with a long stem through it · `c(` a small open c
`r` a small r/x-like letter · `dd` a large double loop like two deltas

New shapes: many pages have signs that are not in the list. Give each a short name in curly brackets, e.g. `{delta-crossed}`, use the SAME name every time, and explain the names in a last section of your file headed `# NEW SIGNS`. Dots between signs are only separators: leave them out (three dots in a triangle are the sign `:.`). A sign written above the line: `^` before the token. Lines or words struck out: `{struck}`.
Look at each half-line picture closely; if signs are small, crop and enlarge with Python (PIL) before reading. Never decode, and do not use OCR.

## Worked example (pictures example/P1_01-03.png and example/P1_04-06.png, lines 02 to 06, same cipher; compare before you start; do not transcribe these)
P1 02: [clear] {large z} Y S/ -o 17 a- oo = sq 13 :. 17 r += X\ T o+ X mo 17 a- ny phi@ phi/ o^+ = n, T sq w_ Y 10 ooo 17 phi@ sl uq :.
P1 03: T g 13 208 205 12 S/ 205 #p 200 208 dd phi@ 13 oo 206 7 13 T 208 a- 17 X o^+ 13 oo = 211 200 o= o+ T X th Y a- S/ += th uq phi@ 208 X HH T n,
P1 04: 13 10 xoo X\ r 208 sq 204 36 218 sl Y ooo T tri S/ sq Y sl 13 14= phi/ T a- 211 mo X\ {blotted} 13 oo c( 17 += o^+ 17 211 X\ -o ff- 10 oo o^+ 17 ny 13 T ooo 17
P1 05: o= X\ ooo 211 oo 208 a- ff- 12 X\ Y 7 a- oo 17 13 sl sq 13 ooo o+ o 10 13 T 40 17 X\ T ooo th T 7 208 ooo 16 th mo 13 n, Y SS o= HH o^+ oo X\ 10 oo 17
P1 06: a- 212 oo th T ooo 16 17 10 oo S/ T 4X Y X\ -o o= 17 10 a- 13 g c( S/ 14= sq 208 o^+ ooo 13 7 th phi@ oo 13 T sq 13 10 7 HH n, oo = 8/ T 13 ooo X 3 H2 ff-
