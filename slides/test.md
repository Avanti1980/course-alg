---
presentation:
  margin: 0
  center: false
  transition: "none"
  enableSpeakerNotes: true
  slideNumber: "c/t"
  navigationMode: "linear"
---

@import "../css/font-awesome-4.7.0/css/font-awesome.css"
@import "../css/theme/solarized.css"
@import "../css/logo.css"
@import "../css/font.css"
@import "../css/color.css"
@import "../css/margin.css"
@import "../css/table.css"
@import "../css/main.css"
@import "../plugin/zoom/zoom.js"
@import "../plugin/notes/notes.js"
@import "../plugin/customcontrols/plugin.js"
@import "../plugin/customcontrols/style.css"
@import "../plugin/chalkboard/plugin.js"
@import "../plugin/chalkboard/style.css"
@import "../plugin/reveal.js-menu/menu.js"

<!-- slide data-notes="" -->

##### 正确性

---

定理：对$\forall u \in \sc$，当其被加入到$\sc$时有$d[u] = \delta (s,u)$，之后不会再更新

<div class="top2"></div>

证明：初始$\sc = \emptyset$，之后源点$s$第一个加入$\sc$，显然$d[s] = \delta (s,s) = 0$

反证法，设$u$是<span class="blue">第一个</span>加入$\sc$时$d[u] \ne \delta (s,u)$的点，图中必存在$s$到$u$的路径，否则$d[u] = \delta (s,u) = \infty$，与假设矛盾

设$s$到$u$的最短路径为$p$，则$u$必然是路径上第一个 (也是唯一一个) 不在$\sc$中的点，否则$u$前还有$y \not \in \sc$，且$d[y] < d[u]$ (没有负边)，加入$\sc$的应该是$y$而不是$u$

<img src="../tikz/sssp/dijkstra-proof.svg" class="lefta right8 width35 top-2">

<!-- slide vertical=true data-notes="" -->

##### 正确性

---

设$u$的前驱$x \in \sc$，$x$在$u$之前加入$\sc$，因此$d[x] = \delta(s,x)$

在$x$加入$\sc$时会更新$x$所有出边指向点的最短路径估计值

$d[u] = d[x] + w(x,u) = \delta(s,x) + w(x,u)$

根据最优子结构性，$d[u] = \delta(s,u)$

<img src="../tikz/sssp/dijkstra-proof.svg" class="lefta right8 width35 top-10">
