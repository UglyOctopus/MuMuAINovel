# MuMuAINovel 项目框架梳理

## 一、项目概述

**MuMuAINovel** 是一个AI辅助小说创作平台，提供从灵感生成到完整小说创作的全流程工具。项目采用现代化的前后端分离架构，深度集成多种AI模型，支持多用户协作和长期故事记忆管理。

**版本**: 1.3.5 (马年春节特别版本)

## 二、技术架构

### 整体架构：前后端分离
```
前端 (React + TypeScript + Ant Design)
    ↓ HTTP/WebSocket
后端 (FastAPI + PostgreSQL + SQLAlchemy)
    ↓ ORM
数据库 (PostgreSQL + ChromaDB向量数据库)
```

### 后端技术栈
- **Web框架**: FastAPI 0.121.0 (高性能异步框架)
- **数据库**: PostgreSQL + SQLAlchemy 2.0.25 + Alembic迁移
- **AI集成**:
  - OpenAI GPT-4/3.5 (GPT-4o-mini为默认模型)
  - Anthropic Claude
  - Google Gemini
- **向量数据库**: ChromaDB (用于长期记忆系统)
- **认证系统**: LinuxDO OAuth2 + 本地账户双模式
- **核心依赖库**:
  - Pydantic: 数据验证和序列化
  - httpx: 异步HTTP客户端
  - MCP (Model Context Protocol): AI工具扩展协议
  - sentence-transformers: 文本向量化

### 前端技术栈
- **框架**: React 18.3.1 + TypeScript
- **UI组件库**: Ant Design 5.27.6 (中文优化)
- **状态管理**: Zustand 5.0.8 (轻量级状态管理)
- **路由**: React Router DOM 6.28.0
- **构建工具**: Vite 7.1.7
- **交互增强**: @dnd-kit (拖拽排序库)
- **HTTP客户端**: Axios 1.12.2
- **其他**: canvas-confetti (庆祝效果), dayjs (日期处理)

## 三、目录结构详解

### 项目根目录
```
MuMuAINovel/
├── backend/                    # 后端服务
├── frontend/                   # 前端应用
├── images/                     # 项目图片资源
├── logs/                       # 应用日志目录
├── .env                        # 环境配置文件
├── .env.docker                 # Docker环境配置
├── docker-compose.yml          # Docker编排配置
├── Dockerfile                  # Docker构建文件
├── README.md                   # 项目说明文档
└── PROJECT_FRAMEWORK.md        # 项目框架文档 (本文档)
```

### 后端目录结构 (`backend/`)
```
backend/
├── alembic/                    # 数据库迁移管理
│   ├── postgres/               # PostgreSQL迁移脚本
│   └── sqlite/                 # SQLite迁移脚本
├── app/                        # 应用核心代码
│   ├── api/                    # API路由层 (RESTful接口)
│   │   ├── projects.py         # 项目管理API
│   │   ├── chapters.py         # 章节管理API
│   │   ├── characters.py       # 角色管理API
│   │   ├── outlines.py         # 大纲管理API
│   │   ├── relationships.py    # 关系管理API
│   │   ├── organizations.py    # 组织管理API
│   │   ├── auth.py             # 认证授权API
│   │   ├── settings.py         # 系统设置API
│   │   ├── writing_styles.py   # 写作风格API
│   │   ├── memories.py         # 记忆管理API
│   │   ├── foreshadows.py      # 伏笔管理API
│   │   ├── prompt_workshop.py  # 提示词工坊API
│   │   ├── mcp_plugins.py      # MCP插件管理API
│   │   └── common.py           # 公共API函数
│   ├── models/                 # 数据模型层 (SQLAlchemy ORM)
│   │   ├── project.py          # 项目模型
│   │   ├── chapter.py          # 章节模型
│   │   ├── character.py        # 角色模型
│   │   ├── outline.py          # 大纲模型
│   │   ├── relationship.py     # 关系模型
│   │   ├── organization.py     # 组织模型
│   │   ├── career.py           # 职业模型
│   │   ├── memory.py           # 记忆模型
│   │   ├── foreshadow.py       # 伏笔模型
│   │   ├── writing_style.py    # 写作风格模型
│   │   ├── prompt_workshop.py  # 提示词工坊模型
│   │   ├── user.py             # 用户模型
│   │   ├── setting.py          # 设置模型
│   │   ├── generation_history.py # 生成历史模型
│   │   ├── analysis_task.py    # 分析任务模型
│   │   ├── batch_generation_task.py # 批量生成任务模型
│   │   └── regeneration_task.py # 重写任务模型
│   ├── schemas/                # 数据模式层 (Pydantic)
│   │   ├── project.py          # 项目数据验证
│   │   ├── chapter.py          # 章节数据验证
│   │   ├── character.py        # 角色数据验证
│   │   ├── outline.py          # 大纲数据验证
│   │   ├── relationship.py     # 关系数据验证
│   │   ├── organization.py     # 组织数据验证
│   │   ├── memory.py           # 记忆数据验证
│   │   ├── foreshadow.py       # 伏笔数据验证
│   │   ├── user.py             # 用户数据验证
│   │   ├── setting.py          # 设置数据验证
│   │   ├── regeneration.py     # 重写任务数据验证
│   │   └── batch_generation.py # 批量生成数据验证
│   ├── services/               # 业务逻辑层
│   │   ├── ai_service.py       # AI服务核心 (多模型调度)
│   │   ├── prompt_service.py   # 提示词管理服务
│   │   ├── plot_analyzer.py    # 剧情分析服务
│   │   ├── memory_service.py   # 长期记忆服务
│   │   ├── foreshadow_service.py # 伏笔管理服务
│   │   ├── import_export_service.py # 导入导出服务
│   │   ├── chapter_context_service.py # 章节上下文服务
│   │   ├── character_state_update_service.py # 角色状态更新服务
│   │   ├── chapter_regenerator.py # 章节重写服务
│   │   └── writing_style_manager.py # 写作风格管理器
│   ├── middleware/             # 中间件层
│   │   ├── auth.py             # 认证中间件
│   │   └── logging.py          # 日志中间件
│   ├── utils/                  # 工具函数
│   │   ├── sse_response.py     # SSE响应工具
│   │   └── ... (其他工具函数)
│   ├── constants/              # 常量定义
│   │   ├── ai.py               # AI相关常量
│   │   └── ... (其他常量)
│   ├── database.py             # 数据库配置
│   ├── main.py                 # FastAPI应用入口
│   └── logger.py               # 日志配置
├── scripts/                    # 脚本文件
│   ├── entrypoint.sh           # Docker入口脚本
│   ├── migrate.py              # 数据库迁移脚本
│   └── init_postgres.sql       # PostgreSQL初始化脚本
├── requirements.txt            # Python依赖列表
├── alembic-postgres.ini        # PostgreSQL迁移配置
└── alembic-sqlite.ini          # SQLite迁移配置
```

### 前端目录结构 (`frontend/`)
```
frontend/
├── src/
│   ├── pages/                  # 页面组件
│   │   ├── ProjectList.tsx     # 项目列表页
│   │   ├── ProjectDetail.tsx   # 项目详情页
│   │   ├── Chapters.tsx        # 章节管理页
│   │   ├── Characters.tsx      # 角色管理页
│   │   ├── Outline.tsx         # 大纲管理页
│   │   ├── Relationships.tsx   # 关系管理页
│   │   ├── Organizations.tsx   # 组织管理页
│   │   ├── Foreshadows.tsx     # 伏笔管理页
│   │   ├── PromptWorkshop.tsx  # 提示词工坊页
│   │   ├── Settings.tsx        # 系统设置页
│   │   └── Login.tsx           # 登录页
│   ├── components/             # 可复用组件
│   │   ├── AIProjectGenerator.tsx  # AI项目生成器
│   │   ├── ChapterAnalysis.tsx     # 章节分析组件
│   │   ├── MemorySidebar.tsx       # 记忆侧边栏
│   │   ├── SpringFestival.tsx      # 春节主题装饰组件
│   │   ├── ChangelogModal.tsx      # 更新日志弹窗
│   │   ├── ProjectWizard.tsx       # 项目创建向导
│   │   ├── ChapterGenerator.tsx    # 章节生成器
│   │   ├── CharacterEditor.tsx     # 角色编辑器
│   │   ├── OutlineEditor.tsx       # 大纲编辑器
│   │   ├── RelationshipGraph.tsx   # 关系图组件
│   │   ├── ForeshadowTimeline.tsx  # 伏笔时间线
│   │   ├── PromptTemplateEditor.tsx # 提示词模板编辑器
│   │   └── ... (其他组件)
│   ├── services/               # API服务层
│   │   ├── api.ts              # API客户端配置
│   │   ├── projectService.ts   # 项目相关API
│   │   ├── chapterService.ts   # 章节相关API
│   │   ├── characterService.ts # 角色相关API
│   │   ├── outlineService.ts   # 大纲相关API
│   │   ├── relationshipService.ts # 关系相关API
│   │   ├── organizationService.ts # 组织相关API
│   │   ├── memoryService.ts    # 记忆相关API
│   │   ├── foreshadowService.ts # 伏笔相关API
│   │   ├── authService.ts      # 认证相关API
│   │   ├── settingService.ts   # 设置相关API
│   │   ├── promptWorkshopService.ts # 提示词工坊API
│   │   └── mcpPluginService.ts # MCP插件API
│   ├── store/                  # 状态管理
│   │   ├── projectStore.ts     # 项目状态管理
│   │   ├── chapterStore.ts     # 章节状态管理
│   │   ├── characterStore.ts   # 角色状态管理
│   │   ├── outlineStore.ts     # 大纲状态管理
│   │   ├── authStore.ts        # 认证状态管理
│   │   ├── settingStore.ts     # 设置状态管理
│   │   └── uiStore.ts          # UI状态管理
│   ├── types/                  # TypeScript类型定义
│   │   ├── project.ts          # 项目类型
│   │   ├── chapter.ts          # 章节类型
│   │   ├── character.ts        # 角色类型
│   │   ├── outline.ts          # 大纲类型
│   │   ├── relationship.ts     # 关系类型
│   │   ├── memory.ts           # 记忆类型
│   │   ├── user.ts             # 用户类型
│   │   └── api.ts              # API响应类型
│   ├── utils/                  # 工具函数
│   │   ├── dateUtils.ts        # 日期工具
│   │   ├── stringUtils.ts      # 字符串工具
│   │   ├── validationUtils.ts  # 验证工具
│   │   └── ... (其他工具)
│   ├── App.tsx                 # 应用根组件
│   ├── main.tsx                # 应用入口
│   ├── index.css               # 全局样式
│   └── vite-env.d.ts           # Vite环境类型
├── public/                     # 静态资源
├── package.json                # 前端依赖配置
├── vite.config.ts              # Vite构建配置
├── tsconfig.json               # TypeScript配置
├── tsconfig.node.json          # Node.js TypeScript配置
└── index.html                  # HTML入口文件
```

## 四、核心功能模块

### 1. 项目管理模块
- **项目创建**: 支持AI智能生成或手动创建
- **项目设置**: 字数目标、章节数、叙事视角等配置
- **创作状态跟踪**: 实时统计字数、完成进度
- **数据管理**: 导入导出、备份恢复
- **多项目支持**: 同时管理多个小说项目

### 2. 大纲管理模块
- **两种大纲模式**:
  - **一对一模式**: 传统大纲-章节对应关系
  - **一对多模式**: 细化大纲，支持章节扩展和子章节
- **AI大纲生成**: 基于主题和类型智能生成大纲
- **大纲编辑**: 可视化编辑、拖拽排序
- **大纲扩展**: 根据创作进度动态调整大纲

### 3. 章节管理模块
- **章节创建**: 手动创建或基于大纲生成
- **AI章节生成**: 基于上下文智能生成章节内容
- **批量生成**: 支持多章节同时生成，提高效率
- **章节重写**: 根据分析结果优化章节质量
- **扩展计划**: 章节内容细化规划
- **实时进度**: SSE推送生成状态，实时反馈

### 4. 角色管理模块
- **角色创建**: 详细角色属性定义（姓名、年龄、性格等）
- **职业系统**: 多职业支持，职业属性关联
- **关系网络**: 角色关系定义和管理
- **组织架构**: 势力组织创建和管理
- **角色状态**: 角色状态追踪和更新
- **角色发展**: 角色成长轨迹记录

### 5. 世界构建模块
- **时间背景**: 故事时间线设定
- **地理位置**: 世界观地图和地点设定
- **氛围基调**: 故事氛围和风格设定
- **世界规则**: 特殊规则和设定管理

### 6. AI辅助创作模块
- **多模型支持**: OpenAI GPT系列、Gemini、Claude
- **智能提示词**: 上下文感知的提示词生成和优化
- **剧情分析**: 自动分析章节质量，提供改进建议
- **长期记忆系统**: 向量数据库存储故事记忆，保持一致性
- **伏笔管理**: 智能伏笔追踪、提醒和管理
- **写作风格**: 自定义写作风格，保持文风一致

### 7. 提示词工坊模块
- **模板管理**: 提示词模板创建、编辑、分类
- **模板共享**: 社区模板分享和复用
- **自定义提示词**: 用户自定义创作提示词
- **MCP插件**: 扩展AI工具能力，支持自定义工具

### 8. 用户系统模块
- **双模式认证**: LinuxDO OAuth2 + 本地账户
- **用户设置**: 个性化创作偏好配置
- **数据隔离**: 多用户数据安全隔离
- **会话管理**: 会话过期和自动刷新
- **权限控制**: 项目访问权限验证

## 五、数据库设计

### 核心数据表（15+个）

| 表名 | 描述 | 关键字段 |
|------|------|----------|
| **projects** | 项目主表 | id, user_id, title, target_words, current_words, status |
| **outlines** | 大纲表 | id, project_id, title, content, chapter_count |
| **chapters** | 章节表 | id, project_id, outline_id, title, content, word_count, status |
| **characters** | 角色表 | id, project_id, name, age, personality, background |
| **careers** | 职业表 | id, name, description, attributes |
| **character_careers** | 角色职业关联表 | character_id, career_id |
| **character_relationships** | 角色关系表 | id, project_id, from_character_id, to_character_id, relationship_type |
| **organizations** | 组织表 | id, project_id, name, type, description |
| **organization_members** | 组织成员表 | organization_id, character_id, role |
| **story_memories** | 故事记忆表 | id, project_id, content, embedding, memory_type |
| **foreshadows** | 伏笔表 | id, project_id, content, status, expected_chapter |
| **plot_analysis** | 剧情分析表 | id, chapter_id, analysis_result, suggestions |
| **writing_styles** | 写作风格表 | id, user_id, name, description, style_config |
| **prompt_templates** | 提示词模板表 | id, user_id, name, content, category |
| **users** | 用户表 | id, username, email, password_hash, auth_type |
| **settings** | 用户设置表 | user_id, default_ai_provider, default_model, chapter_count, words_per_chapter |

### 数据关系特点
- **用户隔离**: 所有核心数据通过`user_id`字段实现多用户数据隔离
- **外键约束**: 完善的级联删除和更新约束，确保数据完整性
- **JSON字段**: 使用JSON字段存储复杂配置和状态信息
- **索引优化**: 关键查询字段建立索引，提高查询性能
- **迁移管理**: Alembic管理数据库版本，支持平滑升级

### 向量数据库集成
- **ChromaDB**: 用于长期记忆系统的向量存储
- **sentence-transformers**: 文本向量化模型
- **语义搜索**: 基于向量相似度的记忆检索
- **离线模式**: 构建时预下载模型，支持离线运行

## 六、API设计

### RESTful API结构

#### 项目管理API
```
GET    /api/projects                    # 获取项目列表
POST   /api/projects                    # 创建项目
GET    /api/projects/{id}               # 获取项目详情
PUT    /api/projects/{id}               # 更新项目
DELETE /api/projects/{id}               # 删除项目
POST   /api/projects/generate           # AI生成项目
```

#### 章节管理API
```
GET    /api/chapters/project/{project_id}      # 获取项目章节列表
POST   /api/chapters                          # 创建章节
GET    /api/chapters/{id}                     # 获取章节详情
PUT    /api/chapters/{id}                     # 更新章节
DELETE /api/chapters/{id}                     # 删除章节
POST   /api/chapters/generate                 # AI生成章节
POST   /api/chapters/batch-generate           # 批量生成章节
POST   /api/chapters/{id}/regenerate          # 重写章节
GET    /api/chapters/{id}/analysis            # 获取章节分析
```

#### 角色管理API
```
GET    /api/characters/project/{project_id}    # 获取项目角色列表
POST   /api/characters                        # 创建角色
GET    /api/characters/{id}                   # 获取角色详情
PUT    /api/characters/{id}                   # 更新角色
DELETE /api/characters/{id}                   # 删除角色
POST   /api/characters/generate               # AI生成角色
```

#### 认证API
```
POST   /api/auth/login                       # 用户登录
POST   /api/auth/register                    # 用户注册
POST   /api/auth/logout                      # 用户登出
GET    /api/auth/me                          # 获取当前用户信息
POST   /api/auth/refresh                     # 刷新访问令牌
GET    /api/auth/linuxdo/callback            # LinuxDO OAuth回调
```

### 认证机制
- **Bearer Token**: JWT令牌认证，包含用户ID和权限信息
- **Session管理**: 会话过期时间120分钟，刷新阈值30分钟
- **权限验证**: 中间件验证项目访问权限，确保数据安全
- **双因素认证**: 支持密码+OAuth双重认证

### 实时通信
- **SSE (Server-Sent Events)**: 用于实时推送生成进度和分析结果
- **WebSocket**: 预留支持实时协作功能
- **长轮询**: 兼容性备选方案

## 七、前端架构

### 组件设计模式
- **容器组件**: 负责数据获取和状态管理
- **展示组件**: 纯UI展示，无状态或仅本地状态
- **智能组件**: 包含业务逻辑的复合组件
- **高阶组件**: 复用逻辑的装饰器组件

### 状态管理策略
- **Zustand Store**: 轻量级状态管理，模块化设计
- **本地状态**: 组件内部状态使用React useState/useReducer
- **上下文共享**: 跨组件共享状态使用React Context
- **URL状态**: 路由参数和查询参数管理页面状态

### 路由设计
- **嵌套路由**: 项目详情页包含子路由（章节、角色等）
- **路由守卫**: 认证检查，未登录重定向到登录页
- **懒加载**: 路由组件动态导入，优化首屏加载
- **路由动画**: 页面切换过渡效果

### UI设计系统
- **Ant Design组件**: 丰富的UI组件库，中文优化
- **自定义主题**: 天青色主题，米汤色背景，墨色文字
- **响应式设计**: 适配桌面、平板、手机不同屏幕
- **无障碍支持**: 键盘导航、屏幕阅读器支持

## 八、部署架构

### Docker容器化部署
```yaml
# docker-compose.yml 核心配置
services:
  postgres:
    image: postgres:18-alpine
    container_name: mumuainovel-postgres
    environment:
      POSTGRES_DB: mumuai_novel
      POSTGRES_USER: mumuai
      POSTGRES_PASSWORD: 123456
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U mumuai -d mumuai_novel"]

  mumuainovel:
    build:
      context: .
      dockerfile: Dockerfile
      args:
        USE_CN_MIRROR: ${USE_CN_MIRROR:-false}
    container_name: mumuainovel
    depends_on:
      postgres:
        condition: service_healthy
    ports:
      - "${APP_PORT:-8000}:8000"
    volumes:
      - ./logs:/app/logs
      - ./.env:/app/.env:ro
      - ./backend:/app/backend:ro
    environment: (从.env文件注入)
```

### 多阶段Docker构建
1. **前端构建阶段**: Node.js环境构建React应用
2. **后端构建阶段**: Python环境安装依赖、下载AI模型
3. **最终镜像**: 最小化运行时镜像，包含构建结果

### 环境配置管理
- **.env文件**: 主环境配置文件
- **.env.docker**: Docker专用配置
- **环境变量优先级**: 命令行 > .env文件 > 默认值
- **配置验证**: 启动时验证必要配置项

### 健康检查与监控
- **应用健康检查**: `/health`端点检查应用状态
- **数据库健康检查**: PostgreSQL连接检查
- **日志管理**: 文件日志和标准输出，支持日志轮转
- **错误监控**: 异常捕获和错误报告

## 九、开发工作流

### 后端开发
```bash
# 1. 环境设置
python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate

# 2. 安装依赖
pip install -r backend/requirements.txt

# 3. 数据库迁移
cd backend
alembic upgrade head

# 4. 运行开发服务器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 前端开发
```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖
npm install

# 3. 运行开发服务器
npm run dev

# 4. 构建生产版本
npm run build
```

### Docker开发
```bash
# 1. 构建并启动服务
docker-compose up --build -d

# 2. 查看日志
docker-compose logs -f mumuainovel

# 3. 进入容器
docker-compose exec mumuainovel bash

# 4. 停止服务
docker-compose down

# 5. 清理数据
docker-compose down -v
```

### 测试
```bash
# 后端测试
pytest backend/tests/

# 前端测试
cd frontend
npm test

# E2E测试
# 使用Cypress或Playwright
```

## 十、项目特色与创新

### 1. AI深度集成创新
- **多模型智能调度**: 自动选择最优AI模型，支持故障转移
- **上下文感知提示词**: 基于故事上下文动态生成提示词
- **长期记忆系统**: 向量数据库存储故事记忆，保持一致性
- **实时剧情分析**: 自动分析章节质量，提供具体改进建议

### 2. 创作流程优化
- **智能创作向导**: 五步向导引导用户完成项目初始化
- **批量处理能力**: 支持多章节同时生成，大幅提高效率
- **一键优化**: 基于分析结果自动重写和优化章节
- **进度可视化**: 实时创作进度统计和可视化展示

### 3. 用户体验设计
- **响应式界面**: 完美适配桌面、平板、手机
- **实时反馈**: SSE推送生成进度，减少用户等待焦虑
- **拖拽交互**: 直观的拖拽排序和关系建立
- **春节主题**: 文化特色的节日主题装饰
- **离线支持**: 关键AI模型预下载，支持离线使用

### 4. 技术架构优势
- **现代化技术栈**: FastAPI + React + TypeScript最佳实践
- **微服务就绪**: 模块化设计，易于拆分为微服务
- **扩展性强**: MCP插件系统支持功能扩展
- **性能优化**: 异步处理、数据库连接池、缓存策略
- **安全可靠**: 完善的认证授权、数据加密、输入验证

### 5. 社区与生态
- **提示词工坊**: 社区共享提示词模板，促进知识共享
- **开源开放**: 完全开源，支持二次开发和定制
- **多语言支持**: 中英文界面，国际化设计
- **文档完善**: 详细的开发文档和使用指南

## 十一、未来规划

### 短期规划 (v1.4-v1.5)
1. **协作功能**: 多用户实时协作创作
2. **语音输入**: 语音转文字创作支持
3. **移动应用**: 开发移动端APP
4. **模板市场**: 丰富的故事模板库

### 中期规划 (v1.6-v2.0)
1. **AI绘图集成**: 角色和场景图像生成
2. **音频生成**: 文本转语音，有声小说制作
3. **出版工具**: 一键排版和电子书生成
4. **数据分析**: 创作习惯分析和优化建议

### 长期愿景
1. **元宇宙集成**: 3D虚拟创作空间
2. **区块链版权**: 作品版权登记和保护
3. **AI导演模式**: 全自动故事生成和改编
4. **教育应用**: 写作教学和创意训练

## 十二、贡献指南

### 代码规范
- **Python**: 遵循PEP 8规范，使用Black格式化
- **TypeScript**: 严格类型检查，ESLint规范
- **提交信息**: 遵循Conventional Commits规范
- **文档**: 代码注释和API文档完整

### 开发流程
1. Fork项目仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request

### 测试要求
- 新功能必须包含单元测试
- API变更必须更新API文档
- 重大变更需要E2E测试验证
- 性能优化需要基准测试数据

## 十三、许可证

本项目采用 **MIT 许可证** - 查看 [LICENSE](LICENSE) 文件了解详情。

## 十四、联系方式

- **项目主页**: [GitHub Repository](https://github.com/yourusername/MuMuAINovel)
- **问题反馈**: [GitHub Issues](https://github.com/yourusername/MuMuAINovel/issues)
- **讨论区**: [GitHub Discussions](https://github.com/yourusername/MuMuAINovel/discussions)
- **文档网站**: [项目文档](https://mumuainovel.docs.example.com)

---

*最后更新: 2026年3月12日*
*版本: 1.3.5 (马年春节特别版本)*

**MuMuAINovel - 让AI成为你的创作伙伴，让故事无限可能**