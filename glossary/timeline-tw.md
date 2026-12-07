---
layout: page
title: 國語運動時間線
ref: timeline
lang: 繁體中文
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
    font-family: 'Songti TC', 'Songti SC', 'STSong', Georgia, serif;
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
    font-family: -apple-system, 'PingFang TC', sans-serif;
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
    font-family: -apple-system, 'PingFang TC', sans-serif;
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

<p class="tl-intro">漢語文字現代化的五個階段——從清末改良者到統一的拼音方案。</p>

<div class="tl-track">

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">第一階段 · 十九世紀末</span>
      <div class="tl-period">切音運動</div>
      <ul>
        <li><span class="year">1892年</span>，盧戇章出版《中國第一快切音新字》，為羅馬字廈腔拼音。</li>
        <li>同期，蔡錫勇的《傳音快字》、沈學的《盛世元音》、力捷三的《閩腔快字》、王炳耀的《拼音字譜》都是類似的有影響的切音方案。</li>
        <li>這一時期的切音運動是局地的、民間的。</li>
      </ul>
    </div>
  </div>

  <div class="tl-item right">
    <div class="tl-card">
      <span class="tl-era">第二階段 · 1900–1912</span>
      <div class="tl-period">簡字運動</div>
      <ul>
        <li><span class="year">1900年</span>，王照出版《官話合聲字母》，此為筆劃式注音字母，以北京官話為標準。該方案得到部分官員認可和支持，一度在北京和直隸地區風行，仍屬民間傳播方式。</li>
      </ul>
    </div>
  </div>

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">第三階段 · 1913–1928</span>
      <div class="tl-period">注音字母+白話文運動</div>
      <ul>
        <li><span class="year">1913年</span>，中華民國教育部第一次讀音統一會召開，票決6500餘字的讀音，並確定注音字母方案。</li>
        <li><span class="year">1916年</span>，國語研究會成立，主張「言文一致」和「國語統一」。</li>
        <li><span class="year">1919年</span>，國語統一籌備會成立，注音字母正式公布，《國音字典》出版。</li>
        <li><span class="year">1920年</span>，教育部通令改「國文」為「國語」，學校開始推行語體文教育。</li>
      </ul>
    </div>
  </div>

  <div class="tl-item right">
    <div class="tl-card">
      <span class="tl-era">第四階段 · 1928–1949</span>
      <div class="tl-period">國語羅馬字+國語運動之推廣</div>
      <ul>
        <li><span class="year">1928年</span>，「中國大辭典編纂處」正式成立，以制定統一的國語標準為工作目標。</li>
        <li><span class="year">1928年</span>，中華民國大學院公布《國語羅馬字拼音法式》，作為繼注音符號後的國音字母第二式。</li>
        <li><span class="year">1932年</span>，教育部簽發《國音常用字彙》，作為修訂後正式執行的國音標準。</li>
        <li><span class="year">1948年</span>，《國語辭典》（四本版）正式出版，標誌著國語運動中國語標準制定的完成。《國語辭典》成為漢語學習的標準，後在臺灣經多次修訂沿用至今。</li>
      </ul>
    </div>
  </div>

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">後國語運動階段 · 1949–1960 · 中國大陸</span>
      <div class="tl-period">漢語拼音+簡化字</div>
      <ul>
        <li><span class="year">1956年</span>，中華人民共和國政府公布《漢字簡化方案》，成為中國大陸漢字標準，一直沿用至今。</li>
        <li><span class="year">1958年</span>，中華人民共和國第一屆全國人民代表大會第五次會議批准公布《漢語拼音方案》，在中國大陸，漢語拼音從此替代注音符號，成為漢字注音工具。</li>
        <li><span class="year">1960年</span>，《現代漢語詞典》（試印本）出版，成為中國大陸漢語學習的標準，後經多次修訂再版，沿用至今。</li>
      </ul>
    </div>
  </div>

</div>
</div>
