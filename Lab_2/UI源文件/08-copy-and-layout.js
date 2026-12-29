// 文案与排版增量。仅用于对应 Pixso 文件的上一版本，节点 ID 由画板生成。
async function updateCopyAndLayout() {
  const plan = {
    edit: {
      "4:25": "本周校园活动",
      "4:26": "查看讲座、演出和运动活动的时间与地点。\n选好场次后即可报名。",
      "4:102": "共 12 场公开活动",
      "4:139": "校园乐队和原创音乐人现场演出",
      "4:157": "演出与入场",
      "4:158": "现场设有自由观演区。\n请提前 20 分钟到场，出示电子票签到。",
      "4:161": "活动开始前可在「我的活动」取消报名。空出的名额按顺序递补。",
      "4:185": "报名成功后，到「我的活动」查看电子票。",
      "4:186": "满额时可加入候补，空出名额后按顺序递补。",
      "4:217": "确认报名",
      "4:218": "请核对个人信息和所选场次。",
      "4:240": "联系方式仅用于本次活动联络，限授权举办方查看。",
      "4:243": "我已阅读参与须知，并确认报名信息无误。",
      "4:267": "提交后可查看报名结果。",
      "4:270": "满额时可加入候补，按请求接收顺序排队。",
      "4:297": "查看报名进度、候补顺位和电子票。",
      "4:345": "有空位时，系统会按顺序递补。",
      "4:353": "递补成功后会收到站内通知，可在本页查看电子票。",
      "4:355": "共 11 条记录",
      "4:408": "活动管理",
      "4:409": "查看活动状态、报名人数和候补名单。",
      "4:545": "填写活动信息、场次和报名条件后提交审核。",
      "4:589": "每个场次分别统计报名与候补人数。",
      "4:606": "活动通过审核后公开展示。",
      "4:736": "取消报名后，空出的名额按候补顺序递补。",
      "4:782": "活动审核",
      "4:783": "核对活动信息、场次和报名条件。",
      "4:820": "驳回时请说明需要修改的内容。",
      "4:825": "审核记录包含处理人、时间和结果。",
      "4:871": "角色权限与操作日志",
      "4:872": "查看各角色的权限范围和最近操作。",
      "4:875": "检票人员仅能核验获授权场次的票据。",
      "4:950": "按操作时间从新到旧排列。",
      "4:987": "将电子票二维码对准取景框",
      "4:1010": "入场凭证",
      "4:1051": "请提前 20 分钟到场。取消报名后，电子票失效。",
      "4:1052": "示例票码，仅供展示",
      "4:1055": "状态与操作确认",
      "4:1056": "报名结果、名额变更和检票异常",
      "4:1061": "电子票已存入「我的活动」。入场时请出示。",
      "4:1068": "报名已于 11 月 13 日 18:00 截止。",
      "4:1075": "名额已满。加入候补后，有空位时按顺序递补。",
      "4:1081": "取消后电子票失效，名额将释放。\n如需参加，请重新报名。",
      "4:1084": "空出的名额将优先分配给候补者。",
      "4:1098": "按报名顺序保留名额，超出的 16 人转入候补。",
      "4:1099": "确认后更新名单，并通知受影响的参与者。",
      "4:1108": "首次签到时间为 18:22:34。",
      "4:1111": "此票对应的报名已取消。",
      "4:1114": "请选择已授权的场次，或联系举办方。",
      "4:1223": "取消后停止报名，已发出的电子票失效。\n系统将通知已报名和候补的参与者。",
      "4:1224": "已有 176 人报名。请核对活动和场次后再确认。",
      "4:1125": "软件工程 · 实验二",
      "4:1128": "按角色查看界面",
      "4:1129": "从活动发布、报名候补到入场签到。",
      "4:1134": "浏览活动、报名和候补\n查看电子票或取消报名",
      "4:1139": "创建活动并提交审核\n管理场次、名额与名单",
      "4:1144": "审核活动与管理角色权限\n查看关键操作记录",
      "4:1149": "选择授权场次，扫码核验\n查看签到结果和名单",
      "4:1150": "画板另附状态与确认、组件与系统反馈示例。界面数据为示例。",
      "4:1153": "组件与系统反馈",
      "4:1154": "常用组件、表单校验和异常提示",
      "4:1178": "可以在「发现活动」浏览近期活动。",
      "4:1192": "请检查网络连接后重试。",
      "4:1197": "可在「我的活动」查看原报名记录和电子票。",
      "4:1205": "请输入有效的手机号。",
      "4:1212": "请先完成在校身份核验，再尝试报名。",
      "4:1215": "中文 Noto Sans SC · 数字 Inter · 基础间距 8 px · 主按钮高 44 px",
      "4:24": "仙林校区",
      "4:300": "2",
      "4:304": "1",
      "4:308": "8",
      "4:347": "3",
      "4:414": "4",
      "4:426": "1",
      "4:28": "查看本周活动",
      "4:269": "满额后可候补",
      "4:309": "已完成签到",
      "4:301": "尚未开始",
      "4:352": "候补进度",
      "4:735": "取消与递补",
      "4:1107": "已签到"
    },
    removals: ["4:35","4:37","4:103","4:189","4:216","4:249","4:273","4:295","4:356","4:407","4:543","4:781","4:870","4:1054","4:1089","4:1115","4:1116","4:1152"],
    shifts: {
      "4:36": {"y":431},
      "4:217": {"y":154},
      "4:218": {"y":209},
      "4:296": {"y":123},
      "4:297": {"y":178},
      "4:408": {"y":116},
      "4:409": {"y":171},
      "4:544": {"y":116},
      "4:545": {"y":171},
      "4:782": {"y":116},
      "4:783": {"y":171},
      "4:871": {"y":116},
      "4:872": {"y":171},
      "4:1055": {"y":44},
      "4:1056": {"y":99},
      "4:1153": {"y":44},
      "4:1154": {"y":99},
      "4:1128": {"y":342},
      "4:1129": {"y":396},
      "4:1133": {"x":86,"y":22},
      "4:1134": {"x":86,"y":68},
      "4:1138": {"x":86,"y":22},
      "4:1139": {"x":86,"y":68},
      "4:1143": {"x":86,"y":22},
      "4:1144": {"x":86,"y":68},
      "4:1148": {"x":86,"y":22},
      "4:1149": {"x":86,"y":68}
    },
    existing: {
      "4:25": "在校园，遇见你的热爱。",
      "4:26": "讲座、音乐、运动与新朋友。\n每一次参与，都让生活多一种可能。",
      "4:102": "公开活动 12 场 · 按活动时间排序",
      "4:139": "把晚风、草坪与喜欢的音乐，装进同一个夜晚。",
      "4:157": "一场属于校园的秋日现场",
      "4:158": "校园乐队、原创音乐人与热爱音乐的你，在草坪上相遇。\n现场设置自由观演区，请提前 20 分钟到场，凭专属电子票签到入场。",
      "4:161": "活动开始前可在“我的活动”中取消报名；释放的名额按候补顺序递补。",
      "4:185": "报名成功后，可在“我的活动”查看电子票。",
      "4:186": "名额已满时可申请候补，按顺序自动递补。",
      "4:217": "离你的下一场热爱，只差一步。",
      "4:218": "确认报名信息，名额分配结果将在提交后展示。",
      "4:240": "仅用于本次活动联络，由授权的举办方查看。",
      "4:243": "我已阅读参与须知，并确认以上信息真实有效。",
      "4:267": "名额以提交后的系统确认结果为准。",
      "4:270": "可选择进入候补；按系统接收顺序排队递补。",
      "4:297": "下一次相遇，已经在路上。",
      "4:345": "空位释放后，系统按候补顺序自动递补。",
      "4:353": "候补成功后会更新为“报名成功”并生成电子票，请留意消息通知。",
      "4:355": "全部记录 11 条 · 仅展示本人相关的报名与候补信息",
      "4:408": "把好想法，变成一场活动。",
      "4:409": "管理你创建的活动、报名进度与现场名单。",
      "4:545": "完整的信息，让参与者更容易作出选择。",
      "4:589": "场次独立分配名额，报名与候补名单分别维护。",
      "4:606": "审核通过后公开展示；活动发布后的关键修改需再次确认。",
      "4:736": "取消报名后释放空位，候补队列按既定顺序自动递补；调整容量前需确认影响范围。",
      "4:782": "每一场活动，都值得认真把关。",
      "4:783": "核对活动内容、场次与报名设置，再作出审核决定。",
      "4:820": "填写补充意见；驳回时请说明需要修改的内容。",
      "4:825": "审核决定将记录操作者、时间及处理结果。",
      "4:871": "职责清晰，每次操作都有迹可循。",
      "4:872": "按角色分配业务权限，并查看关键操作记录。",
      "4:875": "检票人员仅能访问授权活动；报名操作使用参与者身份",
      "4:950": "日志按时间倒序展示 · 普通参与者的个人信息不在此公开展示",
      "4:987": "将参与者电子票二维码放入框内",
      "4:1010": "CAMPUS LIVE",
      "4:1051": "请提前到场；报名取消后电子票将失效。",
      "4:1052": "电子票样例 · 二维码为设计示意",
      "4:1055": "每一步，都有明确回应。",
      "4:1056": "关键业务状态与二次确认弹窗 · 展示文案、动作及影响范围",
      "4:1061": "你的名额已确认。电子票已放入“我的活动”，到场后出示即可。",
      "4:1068": "本场活动于 11月13日 18:00 截止报名，无法继续提交。",
      "4:1075": "可申请顺序候补，空位释放后自动递补；候补不代表报名成功。",
      "4:1081": "取消后将释放名额，当前电子票失效。\n如需再次参加，须重新报名并以当时名额为准。",
      "4:1084": "如存在候补，将按队列顺序自动递补。",
      "4:1098": "按报名顺序保留较早者，超额人员转候补。",
      "4:1099": "确认后将同步名单并通知受影响人员。",
      "4:1108": "首次签到：18:22:34。本次不重复记录。",
      "4:1111": "关联报名已取消，请参与者核对报名状态。",
      "4:1114": "请切换到已授权的活动，或联系举办方。",
      "4:1223": "取消后停止接受新报名，已有电子票失效。\n保留相关业务记录，并向受影响的参与者发送状态变更通知。",
      "4:1224": "将影响 176 位已报名参与者，请与举办方确认后操作。",
      "4:1125": "实验二 · 软件设计与建模 / UI 设计",
      "4:1128": "从一次报名，到一场顺利的相遇。",
      "4:1129": "以四类角色串联活动发布、报名候补和现场检票。界面采用统一色彩、状态和信息层级。",
      "4:1134": "发现活动 → 选择场次 → 确认报名\n我的活动 → 候补进度 → 专属电子票",
      "4:1139": "创建活动 → 提交审核 → 管理活动\n名单与统计 → 容量调整 → 导出名单",
      "4:1144": "活动审核 → 发布 / 驳回\n角色权限 → 关键操作记录",
      "4:1149": "选择授权场次 → 扫码检票\n核验成功 / 重复签到 / 失效票提示",
      "4:1150": "另含：关键状态与确认、系统反馈与组件规范。所有页面均为可编辑图层，数据为示例。",
      "4:1153": "统一的界面语言，清楚的系统反馈。",
      "4:1154": "颜色、文字、表单与异常状态",
      "4:1178": "去发现一场感兴趣的活动，\n让下一段校园故事开始。",
      "4:1192": "网络连接中断，请检查网络后重试。\n已填写的内容将保留。",
      "4:1197": "无需重复提交。原有报名记录保持不变，\n可以前往“我的活动”查看电子票。",
      "4:1205": "请填写有效的联系方式后再提交。",
      "4:1212": "当前账号未完成在校身份核验。\n核验完成后，可重新检查报名资格。",
      "4:1215": "正文：Noto Sans SC · 数字：Inter · 间距：8 / 16 / 24 / 32 · 主操作高 44 px · 不以颜色单独传达状态",
      "4:35": "GO OUT.\nBE PART OF IT.",
      "4:37": "找到下一件值得期待的事",
      "4:103": "集会 · 让校园生活发生",
      "4:189": "集会 · 让校园生活发生",
      "4:216": "REGISTRATION",
      "4:249": "请勿重复提交；系统将保留同一场次的有效报名。",
      "4:273": "集会 · 让校园生活发生",
      "4:295": "MY CAMPUS",
      "4:356": "集会 · 让校园生活发生",
      "4:407": "ORGANIZER",
      "4:543": "EVENT EDITOR",
      "4:781": "REVIEW CENTER",
      "4:870": "ACCESS & RECORDS",
      "4:1054": "STATES & CONFIRMATIONS",
      "4:1089": "取消后的状态将在“我的活动”中保留。",
      "4:1115": "异常结果保留原因，避免无提示的失败。",
      "4:1116": "状态示例用于原型评审；具体取消时限与容量调整规则需与需求方确认。",
      "4:1152": "DESIGN SYSTEM",
      "4:36": "发现活动",
      "4:296": "我的活动",
      "4:544": "创建活动",
      "4:24": "CAMPUS LIFE · 2026",
      "4:300": "02",
      "4:304": "01",
      "4:308": "08",
      "4:347": "03",
      "4:414": "04",
      "4:426": "01",
      "4:28": "探索本周活动  →",
      "4:269": "如果名额刚好用完",
      "4:309": "记录每一次校园相遇",
      "4:301": "你已成功报名的活动",
      "4:352": "候补递补提醒",
      "4:735": "名额与候补同步维护",
      "4:1107": "该电子票已完成签到",
      "4:1133": "普通参与者",
      "4:1138": "活动举办方",
      "4:1143": "平台管理员",
      "4:1148": "现场检票人员"
    },
    layerNames: {
      "4:24": "状态 / 仙林校区",
      "4:28": "按钮 / 查看本周活动",
      "4:269": "提示 / 满额后可候补",
      "4:352": "提示 / 候补进度",
      "4:735": "提示 / 取消与递补",
      "4:1107": "提示 / 已签到"
    }
  };
  const get = id => pixso.getNodeById(id);
  for (const [id, expected] of Object.entries(plan.existing)) {
    const node = get(id);
    if (!node || node.type !== "TEXT" || node.characters !== expected) throw new Error("文字图层已变化：" + id);
  }
  const overview = get("4:1117"), hero = get("4:22"), ticket = get("4:1008");
  const ticketBand = get("4:1009");
  if (!overview || !hero || !ticket || !ticketBand || ticketBand.parent.id !== ticket.id ||
      get("4:1118").parent.id !== overview.id || get("4:23").parent.id !== hero.id) throw new Error("画板结构已变化。");
  const cards = [["4:1130","4:1131","4:1134"],["4:1135","4:1136","4:1139"],["4:1140","4:1141","4:1144"],["4:1145","4:1146","4:1149"]];
  const fonts = new Map();
  for (const id of Object.keys(plan.edit)) {
    const {family,style} = get(id).fontName;
    fonts.set(family+":"+style,{family,style});
  }
  for (const font of fonts.values()) await pixso.loadFontAsync(font);

  const updated = new Set(), created = [];
  for (const [id, value] of Object.entries(plan.edit)) {
    const n = get(id);
    n.characters = value;
    n.name = value.slice(0,45);
    if (plan.layerNames[id]) {
      n.parent.name = plan.layerNames[id];
      updated.add(n.parent.id);
    }
    updated.add(id);
  }
  for (const [id, props] of Object.entries(plan.shifts)) {
    const n = get(id);
    Object.assign(n, props);
    updated.add(id);
  }
  for (const id of plan.removals) get(id).remove();

  function color(hex) {
    const channels = hex.replace("#","").match(/../g).map(x => parseInt(x,16)/255);
    return {r:channels[0],g:channels[1],b:channels[2]};
  }
  function paint(hex) {return [{type:"SOLID",color:color(hex)}];}
  function gradient(from,to) {
    return [{type:"GRADIENT_LINEAR",gradientTransform:[[1,0,0],[0,1,0]],gradientStops:[
      {position:0,color:{...color(from),a:1}},{position:1,color:{...color(to),a:1}}]}];
  }
  function shadow(opacity, blur=12, y=4) {
    return [{type:"DROP_SHADOW",color:{...color("#123B30"),a:opacity},offset:{x:0,y},radius:blur,spread:0,visible:true,blendMode:"NORMAL"}];
  }
  function add(parent,node,name,x,y,w,h,index=parent.children.length) {
    parent.insertChild(index,node);
    node.name=name;
    node.resize(w,h);
    node.x=x;node.y=y;
    created.push(node.id);
    return node;
  }
  const cover = get("4:1118");
  cover.fills = gradient("#103D34","#22594B");
  updated.add(cover.id);
  const artwork=add(overview,pixso.createFrame(),"封面线条",890,0,550,305,1);
  artwork.fills=[];
  artwork.clipsContent=true;
  for (const [x,y,d,hue,opacity] of [[165,-68,420,"#C9E8A3",0.35],[198,-35,354,"#C9E8A3",0.27],[231,-2,288,"#C9E8A3",0.36],[264,31,222,"#B5DF80",0.55]]) {
    const ring=add(artwork,pixso.createEllipse(),"同心圆",x,y,d,d);
    ring.fills=[];ring.strokes=paint(hue);ring.strokeWeight=1.5;ring.opacity=opacity;
  }
  for (const [x,y,d,hue] of [[190,203,11,"#D6F29C"],[396,79,14,"#A5CC76"],[465,204,8,"#D6F29C"]]) {
    const dot=add(artwork,pixso.createEllipse(),"圆点",x,y,d,d);
    dot.fills=paint(hue);
  }
  for (let i=0;i<cards.length;i++) {
    const [cardId, badgeId, descId]=cards[i];
    const card=get(cardId), badge=get(badgeId), desc=get(descId);
    card.effects=shadow(0.08,14,4);
    card.strokes=paint("#DCE6DD");
    badge.resize(42,42);badge.x=22;badge.y=23;badge.cornerRadius=12;
    const tint=["#DCEEE5","#E6EED1","#E3EDF6","#F5E8D8"][i];
    const ink=["#245F4E","#4E6326","#385B75","#75522F"][i];
    badge.fills=paint(tint);
    const number=badge.children[0];
    number.fills=paint(ink);number.fontSize=13;
    number.x=(42-number.width)/2;number.y=(42-number.height)/2;
    desc.resize(535,desc.height);
    updated.add(card.id);updated.add(badge.id);updated.add(number.id);
  }
  hero.fills=gradient("#103D34","#1C5443");updated.add(hero.id);
  const location=get("4:23");
  location.resize(94,28);updated.add(location.id);
  const cta=get("4:28");cta.x=(cta.parent.width-cta.width)/2;updated.add(cta.id);

  for (const id of ["4:54","4:73","4:86","4:298","4:302","4:306","4:412","4:416","4:420","4:424","4:664","4:668","4:672","4:676","4:1008"]) {
    const n=get(id);
    n.effects=shadow(0.07);
    n.strokes=paint("#DDE6DD");
    updated.add(id);
  }
  ticketBand.fills=gradient("#174F43","#286A56");updated.add(ticketBand.id);
  const seal=add(ticketBand,pixso.createEllipse(),"票面圆弧",268,18,134,134,0);
  seal.fills=[];seal.strokes=paint("#BCE29E");seal.strokeWeight=1.5;seal.opacity=0.3;
  const inner=add(ticketBand,pixso.createEllipse(),"票面内环",286,36,98,98,1);
  inner.fills=[];inner.strokes=paint("#BCE29E");inner.strokeWeight=1.5;inner.opacity=0.24;
  const checkText=Object.entries(plan.edit).every(([id,value])=>get(id)?.characters===value);
  const checkPositions=Object.entries(plan.shifts).every(([id,props])=>Object.entries(props).every(([prop,value])=>get(id)?.[prop]===value));
  const checkLayers=Object.entries(plan.layerNames).every(([id,name])=>get(id)?.parent.name===name);
  const checkRemoved=plan.removals.every(id=>!get(id));
  const checkVisual=cover.fills[0].type==="GRADIENT_LINEAR"&&hero.fills[0].type==="GRADIENT_LINEAR"&&ticketBand.fills[0].type==="GRADIENT_LINEAR"&&created.every(id=>get(id));
  const report = [];
  const overflow=[];
  const frames=pixso.currentPage.children.filter(n=>n.type==="FRAME");
  for(const frame of frames){
    const text=frame.findAll(n=>n.type==="TEXT");
    report.push({id:frame.id,children:frame.children.length,text:text.length});
    for(const n of text){
      const p=n.parent;
      if(n.x<-1||n.y<-1||n.x+n.width>p.width+1||n.y+n.height>p.height+1)
        overflow.push({id:n.id,text:n.characters,frame:frame.name,parent:p.name,x:n.x,y:n.y,w:n.width,h:n.height,pw:p.width,ph:p.height});
    }
  }
  if (!checkText || !checkPositions || !checkLayers || !checkRemoved || !checkVisual || overflow.length) {
    throw new Error("画板文案或排版校验失败：" + JSON.stringify(overflow));
  }
  return {updatedNodeIds:[...updated],createdNodeIds:created,removedNodeIds:plan.removals,report};
}

async function updatePosterCopyAndContrast() {
  const changes={
  "4:64":"草坪\n音乐","4:135":"草坪\n音乐","4:260":"草坪\n音乐","4:325":"草坪\n音乐",
  "4:77":"人工\n智能","4:340":"人工\n智能","4:92":"环湖\n晨跑",
  "4:270":"按系统收到报名请求的顺序排队。",
  "4:909":"授权场次",
  "4:1075":"加入候补后，有空位时按顺序递补。",
  "4:1097":"16 人将转入候补","4:1098":"按原报名顺序保留 160 个名额。",
  "4:1150":"所有页面均使用示例数据。"
  };
  const get=id=>pixso.getNodeById(id);
  const fonts=new Map();
  for(const id of Object.keys(changes)){
   const n=get(id);if(n?.type!=="TEXT")throw Error(id);
   const {family,style}=n.fontName;fonts.set(family+":"+style,{family,style});
  }
  for(const font of fonts.values())await pixso.loadFontAsync(font);
  for(const [id,s] of Object.entries(changes)){
   const n=get(id);n.characters=s;n.name=s;
  }
  get("4:1097").parent.name="提示 / 16 人将转入候补";
  get("4:1052").x=(get("4:1001").width-get("4:1052").width)/2;
  const old=[0x73/255,0x81/255,0x7B/255], newer={r:0x5D/255,g:0x6D/255,b:0x65/255};
  const frames=pixso.currentPage.children.filter(n=>n.type==="FRAME");
  const adjusted=[],overflow=[];
  for(const f of frames)for(const n of f.findAll(n=>n.type==="TEXT")){
   const fills=n.fills;
   if(Array.isArray(fills)&&fills.length===1&&fills[0].type==="SOLID"){
    const {r,g,b}=fills[0].color;
    if([r,g,b].every((channel,index)=>Math.abs(channel-old[index])<0.001)){
     n.fills=[{...fills[0],color:newer}];adjusted.push(n.id);
    }
   }
   if(n.x<-1||n.y<-1||n.x+n.width>n.parent.width+1||n.y+n.height>n.parent.height+1)overflow.push(n.id);
  }
  if (overflow.length || Object.entries(changes).some(([id,s])=>get(id).characters!==s)) {
    throw new Error("海报文字或文字边界校验失败：" + JSON.stringify(overflow));
  }
  return {updatedNodeIds:[...new Set([...Object.keys(changes),...adjusted,"4:1052"])],adjusted:adjusted.length};
}

async function alignActivityThumbnails() {
  const label=pixso.getNodeById("4:325");
  const poster=label.parent;
  if(label.characters!=="草坪\n音乐"||poster.name!=="活动视觉海报"||poster.width!==190)throw Error("活动缩略图已变化。");
  const {family,style}=label.fontName;
  await pixso.loadFontAsync({family,style});
  label.fontSize=22;
  label.x=18;
  label.y=(poster.height-label.height)/2;
  poster.cornerRadius=8;
  const second=pixso.getNodeById("4:340").parent;
  second.cornerRadius=8;
  if (label.x + label.width >= 70 || label.y <= 0 || poster.cornerRadius !== 8 || second.cornerRadius !== 8) {
    throw new Error("活动缩略图排版校验失败。");
  }
  return [label.id, poster.id, second.id];
}

const layout = await updateCopyAndLayout();
const finish = await updatePosterCopyAndContrast();
const thumbnails = await alignActivityThumbnails();
return {
  ...layout,
  updatedNodeIds:[...new Set([...layout.updatedNodeIds,...finish.updatedNodeIds,...thumbnails])],
  verified:true,
};
