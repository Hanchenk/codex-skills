# Bid Demo DOCX Generator Workflow Reference

## Requirement Extraction Checklist

- 项目目标：业务目标、建设目标、验收目标。
- 服务范围：要开发、优化、集成、测试、上线的模块。
- 功能要求：逐条拆成可截图页面或页面区域。
- 技术要求：架构、接口、语言、框架、国产化、兼容、性能。
- UI 要求：查询、统计、排序、分页、导出、提示、权限。
- 交付要求：源代码、配置、插件、安装文件、测试报告、总结报告。
- 测试验收：覆盖率、通过率、缺陷密度、稳定运行、接口偏差。
- 人员与进度：岗位、人月、里程碑、成果物。

## Demo System Mapping

Create one screenshot page for each major function, then add supporting pages for technical response claims.

Common page set:

1. 综合工作台 / overview dashboard
2. 核心功能页面 1
3. 核心功能页面 2
4. 核心功能页面 3
5. 核心功能页面 4
6. 接口集成 / data integration
7. 测试验收 / acceptance
8. 运维监控 / operations

## Word Proposal Verification Targets

- Manual page breaks: exactly `0` when forbidden.
- Screenshots: at least one per important functional module.
- Embedded images: no fewer than screenshot count.
- Actual Word page count: use Word COM on Windows when available.
- Approximate 80-page document: tune content and image size until Word COM page count is close, such as 75-90 pages.

## Failure Handling

- If path encoding breaks Chinese filenames, locate files with PowerShell and pass resolved paths as script arguments.
- If Playwright cannot find browsers, install matching browsers inside the project environment.
- If TypeScript build emits temporary files, change build scripts to `tsc --noEmit && vite build`.
- If Word page count is too low or high, adjust content density and regenerate; do not add manual page breaks.
