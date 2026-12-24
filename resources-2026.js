// Source-page metadata verified 2026-12-24. External materials are linked, not republished.
// A verified source page does not imply exam-authority endorsement or verified file contents.
const VERIFIED_2026 = {
  checkedAt: '2026-12-24',
  official: {
    notice: 'https://zjt.fj.gov.cn/hygl/fjsjszyzgzczx/zgks/ksxx/202608/t20260804_7195955.htm',
    hunan: 'https://rst.hunan.gov.cn/hnrsksw/c103094/202608/t20260807_34041627.html',
    qingdao: 'https://hrss.qingdao.gov.cn/ztzl_47/rsks_47/tzgg_47/202608/t20260811_10698607.shtml',
    scores: 'https://zg.cpta.com.cn/examfront/score/initializeCX.htm',
    cpta: 'https://www.cpta.com.cn/',
    pqrc: 'https://www.pqrc.org.cn/',
    standards: 'https://openstd.samr.gov.cn/bzgk/gb/index',
    foundationProject: 'https://github.com/lbl1988/EE-Exam-Basic',
    historicalScoreNotice: 'https://hrss.sz.gov.cn/szksy/fzlm/cxhgbz1/content/post_12624946.html',
    historicalScoreReference: 'https://www.eol.cn/kaoshi/jg/zctmgcs/202611/t20261120_2797206.shtml',
  },
  schedule: [
    {date:'2026-10-31', time:'08:00–11:00', subject:'专业知识（上）', mode:'开卷'},
    {date:'2026-10-31', time:'14:00–17:00', subject:'专业知识（下）', mode:'开卷'},
    {date:'2026-11-01', time:'08:00–11:00', subject:'专业案例（上）', mode:'开卷'},
    {date:'2026-11-01', time:'14:00–17:00', subject:'专业案例（下）', mode:'开卷'},
  ],
  scoreStatus: '福建省考务简章预计2027年1月上旬；全国正式查分日期及2026年度合格标准待官方公告。',
  papers: [
    {id:'p26-gp-know-am',category:'供配电',time:'上午',type:'专业知识',title:'2026年供配电专业知识上午卷解析',sourceUrl:'https://www.hqwx.com/dqgcs-kaoshi/ziliaolm/1470069.html',updatedAt:'2026-12-14'},
    {id:'p26-fs-know-am',category:'发输变电',time:'上午',type:'专业知识',title:'2026年发输变电专业知识上午卷解析',sourceUrl:'https://www.hqwx.com/dqgcs-kaoshi/ziliaolm/1469969.html',updatedAt:'2026-11-16'},
  ].map(p=>({...p,year:2026,sourceName:'环球青藤（原环球网校）',sourceType:'provider',access:'unknown',verificationStatus:'来源页已核验，题目及答案未逐题核验',checkedAt:'2026-12-24',questions:'机构解析入口，非官方答案',desc:'来源页已核验，未下载核对完整题目、答案或访问权限。'})),
  courses: [
    {id:'live26-gp-catalog',category:'供配电',level:'advanced',title:'2026年供配电专业课程归档',sourceUrl:'https://www.namijy.com/index/videolist/id/6.html?page=2',access:'unknown',description:'含精讲、提高、冲刺以及真题讲解目录。'},
    {id:'live26-gp-members',category:'供配电',level:'advanced',title:'2026年供配电精讲班课程目录',sourceUrl:'https://www.namijy.com/index/video/mid/1400.html',access:'membership',description:'相关专业知识与历年真题讲解，付费会员观看。'},
    {id:'live26-fs-catalog',category:'发输变电',level:'advanced',title:'2026年发输变电专业课程归档',sourceUrl:'https://www.namijy.com/index/videolist/id/7.html?page=2',access:'unknown',description:'含精讲、提高、冲刺、模拟及真题讲解目录。'},
    {id:'live26-public',category:'供配电',level:'advanced',title:'2026年公开课：接地、架空线、节能与电能质量',sourceUrl:'https://www.namijy.com/index/video/mid/72.html',access:'public',description:'机构公开课目录，播放设备及具体权限以原站为准。'},
  ].map(c=>({...c,year:2026,sourceName:'纳米教育',teacher:'纳米教育',sourceType:'provider',verificationStatus:'课程目录已核验，未验证逐课播放',checkedAt:'2026-12-24'})),
  // Kept only for backward-compatible access to pre-existing notes and progress.
  // Foundation-exam records must never appear in the professional exam catalogue.
  archivedFoundation: {
    papers: [
      {id:'p26-common-am',category:'公共基础',time:'上午',type:'公共基础',title:'2026年公共基础真题解析',sourceUrl:'https://www.hqwx.com/dqgcs-kaoshi/ziliaolm/1468851.html',updatedAt:'2026-12-16'},
      {id:'p26-gp-basic-pm',category:'供配电',time:'下午',type:'专业基础',title:'2026年供配电专业基础真题解析',sourceUrl:'https://www.hqwx.com/dqgcs-kaoshi/ziliaolm/1470067.html',updatedAt:'2026-12-16'},
      {id:'p26-fs-basic-pm',category:'发输变电',time:'下午',type:'专业基础',title:'2026年发输变电专业基础真题解析',sourceUrl:'https://www.hqwx.com/dqgcs-kaoshi/ziliaolm/1468853.html',updatedAt:'2026-12-08'},
    ].map(p=>({...p,year:2026,sourceName:'环球青藤（原环球网校）',sourceType:'provider',access:'unknown',verificationStatus:'已从专业考试题库归档',checkedAt:'2026-12-24',desc:'历史笔记保留，基础考试资料请使用独立基础考试平台。',archived:true})),
    courses: [
      {id:'live26-basic-public',category:'基础考试',level:'basic',title:'2026年公共及专业基础课程目录',sourceUrl:'https://www.namijy.com/index/videolist/id/39.html',access:'unknown',description:'公共基础、专业基础及冲刺课程；目录可读，课节权限以原站为准。'},
      {id:'live26-basic-members',category:'基础考试',level:'basic',title:'2026年公共基础课节及目录',sourceUrl:'https://www.namijy.com/index/video/mid/1414.html',access:'membership',description:'高数、物理、化学、力学、电工、计算机等课节索引，付费会员观看。'},
    ].map(c=>({...c,year:2026,sourceName:'纳米教育',teacher:'纳米教育',sourceType:'provider',verificationStatus:'已从专业考试课程归档',checkedAt:'2026-12-24',archived:true})),
  },
  missingPapers: [
    {category:'供配电',type:'专业知识',time:'下午'},
    {category:'供配电',type:'专业案例',time:'上午'},
    {category:'供配电',type:'专业案例',time:'下午'},
    {category:'发输变电',type:'专业知识',time:'下午'},
    {category:'发输变电',type:'专业案例',time:'上午'},
    {category:'发输变电',type:'专业案例',time:'下午'},
  ]
};
