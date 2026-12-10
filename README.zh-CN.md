# macOS Glass UI Skill · 中文使用说明

独立公开源码发布候选版 3.0.0-rc.1。面向 Web 工程和 AI Agent 的 Apple 风格磨砂与光学玻璃设计系统，非 Apple 官方产品，不是原生渲染器。

打开 `playground/index.html` 可体验四级材质、胶囊光学效果、实时 CSS 参数、主题、动效与排版密度。将完整 `skills/macos-glass-ui/` 复制到 Agent 支持的 Skills 目录后按名称调用；将 `assets/glass.css` 与 `assets/glass.mjs` 引入项目即可实现局部增强。具体代码见英文 README。React/Vue/Svelte 示例在 `adapters/`；当前尚未完成真实框架编译验证。

## Agent 执行步骤

分析宿主框架、样式、主题、现有交互；读取相应参考文件；在 `data-mg-root` 内选择材质；保留宿主语义及状态；根据字体、间距、圆角和容器宽度适配；执行浏览器验收；明确通过、失败、未运行及人工检查项。正文与数据区默认实色，动态效果仅在局部控件开启，不改变点击区域。

新增可选[控件几何与薄膜光学](skills/macos-glass-ui/references/controls.md)：在原版 `glass.css` 后引入 `assets/controls.css`，按控件选择桌面 36/40/48px 规格，触屏紧凑及普通控件至少 44px；可选择 18/20px 图标、薄膜 M2 和安静图标样式。未启用的控件继续保持原版行为。

## 维护与发布

单一核心源码生成独立演示页：修改 core 或 `playground/source.html` 后执行 `npm run build`，然后 `npm run check`。按英文 README 安装 Playwright，`npm test` 默认三引擎验证。不得将模拟设备等同于真机、将 CSS 断言等同于视觉质量，或将单引擎结果等同于跨框架认证。公开包不得夹带私人名称、内部资源、凭证、专有字体或真实业务数据。当前状态见 `RELEASE-STATUS.md`。

MIT 许可证尚待所有者确认，当前公开源码预览不代表已经授予开源许可。
