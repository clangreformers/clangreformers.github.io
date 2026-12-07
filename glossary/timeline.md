---
layout: page
title: National Language Movement Timeline
ref: timeline
lang: English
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
    font-family: Georgia, 'Times New Roman', 'Songti SC', serif;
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

.tl-item.left {
    margin-left: 0;
    text-align: right;
}

.tl-item.right {
    margin-left: 50%;
    text-align: left;
}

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
    font-size: 0.72rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--tl-accent);
    font-weight: 700;
    margin-bottom: 0.35rem;
    font-family: -apple-system, 'Helvetica Neue', sans-serif;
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

.tl-card ul {
    list-style: none;
    padding: 0;
    margin: 0;
}

.tl-card li {
    position: relative;
    padding-left: 1.1rem;
    margin-bottom: 0.7rem;
    line-height: 1.6;
    font-size: 0.97rem;
    color: var(--tl-ink);
}

.tl-card li:last-child { margin-bottom: 0; }

.tl-card li::before {
    content: "";
    position: absolute;
    left: 0;
    top: 0.62rem;
    width: 5px;
    height: 5px;
    background: var(--tl-accent-soft);
    border-radius: 50%;
}

.year {
    display: inline-block;
    font-weight: 700;
    color: var(--tl-accent);
    font-family: -apple-system, 'Helvetica Neue', sans-serif;
    letter-spacing: 0.02em;
}

@media (max-width: 720px) {
    .tl-track::before {
        left: 18px;
    }
    .tl-item,
    .tl-item.left,
    .tl-item.right {
        width: 100%;
        margin-left: 0;
        padding: 0.6rem 0 0.6rem 2.5rem;
        text-align: left;
    }
    .tl-item.left::before,
    .tl-item.right::before {
        left: 10px;
        right: auto;
    }
    .tl-item.left .tl-card::before,
    .tl-item.right .tl-card::before {
        left: -10px;
        right: auto;
        border-width: 8px 10px 8px 0;
        border-color: transparent var(--tl-card-border) transparent transparent;
    }
    .tl-period { font-size: 1.05rem; }
}
</style>

<div class="tl-wrap">

<p class="tl-intro">Five eras in the modernization of the Chinese script — from late-Qing reformers to a unified phonetic standard.</p>

<div class="tl-track">

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">Era I · Late 19th c.</span>
      <div class="tl-period">Phonetic Spelling (Qieyin) Movement</div>
      <ul>
        <li><span class="year">1892</span> — Lu Zhuangzhang published <em>China's First Quick-Cut New Phonetic Script</em> (中国第一快切音新字), a romanized scheme for the Amoy (Xiamen) dialect.</li>
        <li>Similar and influential phonetic schemes of the same period include Cai Xiyong's <em>Rapid Sound-Transmitting Script</em> (传音快字), Shen Xue's <em>Primary Sounds of a Flourishing Age</em> (盛世元音), Li Jiesan's <em>Quick Script for the Min Dialect</em> (闽腔快字), and Wang Bingyao's <em>Phonetic Spelling Manual</em> (拼音字谱).</li>
        <li>The movement in this period was local and grassroots.</li>
      </ul>
    </div>
  </div>

  <div class="tl-item right">
    <div class="tl-card">
      <span class="tl-era">Era II · 1900–1912</span>
      <div class="tl-period">Simplified Script (Jianzi) Movement</div>
      <ul>
        <li><span class="year">1900</span> — Wang Zhao published the <em>Mandarin Combined-Sound Alphabet</em> (官话合声字母), a stroke-based phonetic alphabet using Beijing Mandarin as its standard. Endorsed and supported by some officials, it was for a time widely used in Beijing and Zhili, though it still spread through non-governmental channels.</li>
      </ul>
    </div>
  </div>

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">Era III · 1913–1928</span>
      <div class="tl-period">Zhuyin Alphabet + Vernacular (Baihua) Movement</div>
      <ul>
        <li><span class="year">1913</span> — The Ministry of Education of the Republic of China convened the first Pronunciation Unification Conference, which voted on the readings of more than 6,500 characters and adopted the Zhuyin alphabet.</li>
        <li><span class="year">1916</span> — The National Language Research Society was founded, advocating "unity of speech and writing" (言文一致) and "unification of the national language" (国语统一).</li>
        <li><span class="year">1919</span> — The Preparatory Committee for the Unification of the National Language was established; the Zhuyin alphabet was officially promulgated, and the <em>Dictionary of National Pronunciation</em> (国音字典) was published.</li>
        <li><span class="year">1920</span> — The Ministry of Education ordered that the school subject "Guowen" (national writing) be renamed "Guoyu" (national language), and schools began teaching in the vernacular written style.</li>
      </ul>
    </div>
  </div>

  <div class="tl-item right">
    <div class="tl-card">
      <span class="tl-era">Era IV · 1928–1949</span>
      <div class="tl-period">Gwoyeu Romatzyh + Promotion of the National Language</div>
      <ul>
        <li><span class="year">1928</span> — The Chinese Dictionary Compilation Office was formally established, with the goal of setting a unified national-language standard.</li>
        <li><span class="year">1928</span> — The Daxueyuan (the Republic's highest education authority) promulgated the <em>Gwoyeu Romatzyh Spelling Rules</em> (国语罗马字拼音法式), as the second form of the national phonetic alphabet after Zhuyin.</li>
        <li><span class="year">1932</span> — The Ministry of Education issued the <em>Vocabulary of Common Characters in National Pronunciation</em> (国音常用字汇), the revised national pronunciation standard put into official effect.</li>
        <li><span class="year">1948</span> — The four-volume <em>Dictionary of the National Language</em> (国语辞典) was published, marking the completion of the national-language standard. It became the standard for learning Chinese and, revised many times in Taiwan, remains in use today.</li>
      </ul>
    </div>
  </div>

  <div class="tl-item left">
    <div class="tl-card">
      <span class="tl-era">Post–National Language Movement Era · 1949–1960 · Mainland China</span>
      <div class="tl-period">Hanyu Pinyin + Simplified Characters</div>
      <ul>
        <li><span class="year">1956</span> — The government of the People's Republic of China published the <em>Chinese Character Simplification Scheme</em> (汉字简化方案), which became the character standard in mainland China and remains in use today.</li>
        <li><span class="year">1958</span> — The 5th Session of the 1st National People's Congress approved and promulgated the <em>Scheme for the Chinese Phonetic Alphabet</em> (汉语拼音方案). In mainland China, Hanyu Pinyin thereafter replaced Zhuyin as the tool for annotating the pronunciation of characters.</li>
        <li><span class="year">1960</span> — The trial edition of the <em>Contemporary Chinese Dictionary</em> (现代汉语词典) was published. It became the standard for learning Chinese in mainland China and, revised and reissued many times, remains in use today.</li>
      </ul>
    </div>
  </div>

</div>
</div>
