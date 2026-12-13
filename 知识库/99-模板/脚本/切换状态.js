// 切换当前笔记的状态前缀：🔄[todo] <-> ✅[closed]
// 用法：在目标笔记中运行本脚本（Templater 用户脚本或快捷键）
const title = tp.file.title;
if (title.startsWith("🔄[todo]")) {
  await tp.file.rename("✅[closed]" + title.slice("🔄[todo]".length));
} else if (title.startsWith("✅[closed]")) {
  await tp.file.rename("🔄[todo]" + title.slice("✅[closed]".length));
} else {
  // 没有前缀，默认补 todo
  await tp.file.rename("🔄[todo]" + title);
}
