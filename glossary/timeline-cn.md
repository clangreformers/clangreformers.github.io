---
layout: page
title: 国语运动时间线
ref: timeline
lang: 简体中文
---

<style>
.tl-wrap {
    --tl-accent: #b8860b;
    --tl-accent-soft: #d4af37;
    --tl-ink: #2c2418;
    --tl-muted: #6b5d4f;
    --tl-spine: #d9cfbf;
    --tl-card: #fffdf8;
    --tl-card-border: #e8dfcc;
    max-width: 980px;
    margin: 0 auto;
    padding: 1rem 1rem 3rem;
    color: var(--tl-ink);
    font-family: 'Songti SC', 'STSong', Georgia, serif;
}

.tl-intro {
    text-align: center;
    color: var(--tl-muted);
    font-style: italic;
    margin-bottom: 3rem;
    font-size: 1.05rem;
}

.tl-track {
    position: relative;
    padding: 1rem 0;
}

.tl-track::before {
    content: "";
    position: absolute;
    top: 0;
    bottom: 0;
    left: 50%;
    width: 2px;
    background: linear-gradient(to bottom,
        transparent 0,
        var(--tl-spine) 40px,
        var(--tl-spine) calc(100% - 40px),
        transparent 100%);
    transform: translateX(-50%);
}

.tl-item {
    position: relative;
    width: 50%;
    padding: 1rem 2.5rem;
    box-sizing: border-box;
}

.tl-item.left { margin-left: 0; text-align: right; }
.tl-item.right { margin-left: 50%; text-align: left; }

.tl-item::before {
    content: "";
    position: absolute;
    top: 2.2rem;
    width: 16px;
    height: 16px;
    background: var(--tl-card);
    border: 3px solid var(--tl-accent);
    border-radius: 50%;
    z-index: 2;
    box-shadow: 0 0 0 4px var(--tl-card);
}

.tl-item.left::before { right: -8px; }
.tl-item.right::before { left: -8px; }

.tl-card {
    background: var(--tl-card);
    border: 1px solid var(--tl-card-border);
    border-radius: 6px;
    padding: 1.25rem 1.5rem 1.4rem;
    box-shadow: 0 2px 8px rgba(40, 30, 15, 0.05);
    text-align: left;
    position: relative;
}

.tl-card::before {
    content: "";
    position: absolute;
    top: 1.5rem;
    width: 0;
    height: 0;
    border-style: solid;
}

.tl-item.left .tl-card::before {
    right: -10px;
    border-width: 8px 0 8px 10px;
    border-color: transparent transparent transparent var(--tl-card-border);
}

.tl-item.right .tl-card::before {
    left: -10px;
    border-width: 8px 10px 8px 0;
    border-color: transparent var(--tl-card-border) transparent transparent;
}

.tl-era {
    display: inline-block;
    font-size: 0.78rem;
    letter-spacing: 0.15em;
    color: var(--tl-accent);
    font-weight: 700;
    margin-bottom: 0.35rem;
    font-family: -apple-system, 'PingFang SC', sans-serif;
}

.tl-period {
    font-size: 1.2rem;
    font-weight: 700;
    color: var(--tl-ink);
    line-height: 1.3;
    margin-bottom: 0.9rem;
    padding-bottom: 0.6rem;
    border-bottom: 1px solid var(--tl-card-border);
}

.tl-card ul { list-style: none; padding: 0; margin: 0; }

.tl-card li {
    position: relative;
    padding-left: 1.1rem;
    margin-bottom: 0.7rem;
    line-height: 1.7;
    font-size: 0.97rem;
    color: var(--tl-ink);
}

.tl-card li:last-child { margin-bottom: 0; }

.tl-card li::before {
    content: "";
    position: absolute;
    left: 0;
    top: 0.7rem;
    width: 5px;
    height: 5px;
    background: var(--tl-accent-soft);
    border-radius: 50%;
}

.year {
    display: inline-block;
    font-weight: 700;
    color: var(--tl-accent);
    font-family: -apple-system, 'PingFang SC', sans-serif;
}

@media (max-width: 720px) {
    .tl-track::before { left: 18px; }
    .tl-item, .tl-item.left, .tl-item.right {
        width: 100%;
        margin-left: 0;
        padding: 0.6rem 0 0.6rem 2.5rem;
        text-align: left;
    }
    .tl-item.left::before, .tl-item.right::before {
        left: 10px; right: auto;
    }
    .tl-item.left .tl-card::before, .tl-item.right .tl-card::before {
        left: -10px; right: auto;
        border-width: 8px 10px 8px 0;
        border-color: transparent var(--tl-card-border) transparent transparent;
    }
    .tl-period { font-size: 1.05rem; }
}
</style>

<div class="tl-wrap">

<p class="tl-intro">汉语文字现代化的五个阶段——从清末改良者到统一的拼音方案。</p>

<div class="tl-track">

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">第一阶段 · 十九世纪末</span>
      <div class="tl-period">切音运动</div>
      <ul>
        <li><span class="year">1892年</span>，卢戆章出版《中国第一快切音新字》，为罗马字厦腔拼音。</li>
        <li>同期，蔡锡勇的《传音快字》、沈学的《盛世元音》、力捷三的《闽腔快字》、王炳耀的《拼音字谱》都是类似的有影响的切音方案。</li>
        <li>这一时期的切音运动是局地的、民间的。</li>
      </ul>
    </div>
  </div>

  <div class="tl-item right">
    <div class="tl-card">
      <span class="tl-era">第二阶段 · 1900–1912</span>
      <div class="tl-period">简字运动</div>
      <ul>
        <li><span class="year">1900年</span>，王照出版《官话合声字母》，此为笔划式注音字母，以北京官话为标准。该方案得到部分官员认可和支持，一度在北京和直隶地区风行，仍属民间传播方式。</li>
      </ul>
    </div>
  </div>

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">第三阶段 · 1913–1928</span>
      <div class="tl-period">注音字母+白话文运动</div>
      <ul>
        <li><span class="year">1913年</span>，中华民国教育部第一次读音统一会召开，票决6500余字的读音，并确定注音字母方案。</li>
        <li><span class="year">1916年</span>，国语研究会成立，主张"言文一致"和"国语统一"。</li>
        <li><span class="year">1919年</span>，国语统一筹备会成立，注音字母正式公布，《国音字典》出版。</li>
        <li><span class="year">1920年</span>，教育部通令改"国文"为"国语"，学校开始推行语体文教育。</li>
      </ul>
    </div>
  </div>

  <div class="tl-item right">
    <div class="tl-card">
      <span class="tl-era">第四阶段 · 1928–1949</span>
      <div class="tl-period">国语罗马字+国语运动之推广</div>
      <ul>
        <li><span class="year">1928年</span>，"中国大辞典编纂处"正式成立，以制定统一的国语标准为工作目标。</li>
        <li><span class="year">1928年</span>，中华民国大学院公布《国语罗马字拼音法式》，作为继注音符号后的国音字母第二式。</li>
        <li><span class="year">1932年</span>，教育部签发《国音常用字汇》，作为修订后正式执行的国音标准。</li>
        <li><span class="year">1948年</span>，《国语辞典》（四本版）正式出版，标志着国语运动中国语标准制定的完成。《国语辞典》成为汉语学习的标准，后在台湾经多次修订沿用至今。</li>
      </ul>
    </div>
  </div>

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">后国语运动阶段 · 1949–1960 · 中国大陆</span>
      <div class="tl-period">汉语拼音+简化字</div>
      <ul>
        <li><span class="year">1956年</span>，中华人民共和国政府公布《汉字简化方案》，成为中国大陆汉字标准，一直沿用至今。</li>
        <li><span class="year">1958年</span>，中华人民共和国第一届全国人民代表大会第五次会议批准公布《汉语拼音方案》，在中国大陆，汉语拼音从此替代注音符号，成为汉字注音工具。</li>
        <li><span class="year">1960年</span>，《现代汉语词典》（试印本）出版，成为中国大陆汉语学习的标准，后经多次修订再版，沿用至今。</li>
      </ul>
    </div>
  </div>

</div>
</div>
