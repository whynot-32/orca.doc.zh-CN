(() => {
  "use strict";
  const $ = selector => document.querySelector(selector);
  const input = $("#orca-search"), results = $("#results"), toggle = $("#toggle");
  const page = document.body.dataset.base;
  const rows = window.ORCA_INDEX.map(([n, title, slug, group, text, offsets]) => ({
    n, title, group, text, offsets, key: (n+' '+title+' '+slug+' '+group).toLowerCase(), lower:text.toLowerCase()
  }));
  let active = -1;
  function showNav(visible) {
    document.body.classList.toggle("open",visible);
    toggle.setAttribute("aria-expanded",String(visible));
    const link = $('nav [aria-current]');
    if (link) $("nav").scrollTop = link.offsetTop - $("nav").clientHeight * .35;
  }
  showNav(false);
  toggle.addEventListener("click",()=>showNav(!document.body.classList.contains("open")));
  const hide = () => {results.hidden = true;active = -1};
  document.addEventListener("click",e=>{
    if (!e.target.closest("#finder")) hide();
    if (document.body.classList.contains("open") && !e.target.closest("nav,#toggle")) showNav(false);
  });
  function node(tag, parent, text) {
    const el = document.createElement(tag);
    if (text) el.textContent=text;
    parent.appendChild(el);
    return el;
  }
  function search() {
    const term=input.value.trim().toLowerCase();
    if (!term) {hide();return}
    const words=term.split(/\s+/);
    const matches = [];
    for (const row of rows) {
      if (!words.every(w=>row.key.includes(w)||row.lower.includes(w))) continue;
      const score = (row.title.toLowerCase().includes(term)?10:0) + words.filter(w=>row.key.includes(w)).length*3 + (row.lower.includes(term)?1:0);
      matches.push({row,score});
    }
    matches.sort((a,b)=>b.score-a.score);
    results.replaceChildren();results.hidden=false;active=-1;results.scrollTop=0;
    node("small",results,matches.length ? "找到 "+matches.length+" 篇文档　↑ ↓ 选择　Enter 打开" : "没有匹配的文档，请换个关键词。");
    for (const {row} of matches) {
      const a=node("a",results);
      a.href=page+row.n+".html";
      node("b",a,row.n+"　"+row.title);
      const snippet=node("span",a);
      const needle = row.lower.includes(term)?term:words.find(w=>row.lower.includes(w));
      if (!needle) {snippet.textContent=row.text.slice(0,90)+"…";continue}
      const at=row.lower.indexOf(needle), start=Math.max(0,at-32),end=at+needle.length;
      if(!row.key.includes(term)) {
        let id="";
        for (const [i,anchor] of row.offsets) {if (i>at) break;id=anchor}
        if (id) a.href+="#"+id;
      }
      a.addEventListener("click",()=>{hide();input.blur()});
      snippet.append((start?"…":"")+row.text.slice(start,at));
      node("mark",snippet,row.text.slice(at,end));
      snippet.append(row.text.slice(end,end+60)+(end+60<row.text.length?"…":""));
    }
  }
  input.addEventListener("focus",search);
  input.addEventListener("input",search);
  document.addEventListener("keydown",e=>{
    if (e.isComposing) return;
    if (e.key==="Escape") {hide();showNav(false);input.blur();return}
    if(e.key==="/" && !e.ctrlKey && !e.metaKey && !e.altKey && document.activeElement!==input) {
      e.preventDefault();input.focus();input.select();return;
    }
    if (document.activeElement!==input || results.hidden) return;
    const items=results.querySelectorAll("a");if(!items.length)return;
    if(e.key==="Enter"){e.preventDefault();items[Math.max(0,active)].click();return}
    if(e.key!=="ArrowUp" && e.key!=="ArrowDown")return;
    e.preventDefault();
    if(active>=0)items[active].classList.remove("selected");
    active=active<0?(e.key==="ArrowUp"?items.length-1:0):(active+(e.key==="ArrowUp"?-1:1)+items.length)%items.length;
    items[active].classList.add("selected");
    items[active].scrollIntoView({block:"nearest"});
  });
  for (const block of document.querySelectorAll(".sample")) {
    const button=node("button",block,"复制");
    button.className="copy";button.setAttribute("aria-label","复制代码");
    button.addEventListener("click",async()=>{
      const code=block.querySelector("code");
      try {await navigator.clipboard.writeText(code.textContent.replace(/\n$/,""));button.textContent="已复制"}
      catch {
        const range=document.createRange(),selection=window.getSelection();
        range.selectNodeContents(code);selection.removeAllRanges();selection.addRange(range);
        let ok=false;try{ok=document.execCommand("copy")}catch{}
        if(ok)selection.removeAllRanges();
        button.textContent=ok?"已复制":"已选中";
      }
      setTimeout(()=>button.textContent="复制",1600);
    });
  }
  const toc=[...document.querySelectorAll("aside a")].map(a=>[a,document.getElementById(a.hash.slice(1))]).filter(([,el])=>el);
  let current=null;
  function highlight() {
    let next=null;
    for (const [link,section] of toc) {if(section.getBoundingClientRect().top>116)break;next=link}
    if (current===next)return;
    if (current) current.classList.remove("on");current=next;
    if (current) {
      current.classList.add("on");
      const box=current.parentElement;
      if (current.offsetTop<box.scrollTop || current.offsetTop+current.offsetHeight>box.scrollTop+box.clientHeight) box.scrollTop=current.offsetTop-50;
    }
  }
  window.addEventListener("scroll",highlight,{passive:true});highlight();
})();
