# Ultralytics 单人科研工作流模板

这是一个基于 YOLOv8 (Ultralytics) 的单人科研项目模板，集成了轻量化的 Git Flow 工作流。

## 📁 目录结构

```
.
├── experiments/          # 实验记录（核心资产）
│   └── _TEMPLATE/        # 实验记录模板
├── train.py              # 训练入口脚本
├── .gitignore            # 针对 YOLO 优化的忽略配置
└── README.md             # 项目说明
```

## 🚀 快速开始

1. **安装依赖**:
   ```bash
   pip install ultralytics
   ```

2. **运行测试**:
   ```bash
   python train.py
   ```

## 🛠️ 单人 Git Flow 工作流指南

本项目采用“主线稳定、分支实验”的策略：

- **`main`**: 稳定的基线版本（Milestones）。
- **`develop`**: 日常开发主线。
- **`feature/*`**: 具体的实验分支（如 `feature/mosaic-ablation`）。

### 常用操作

**1. 开始一个新实验**
```bash
git checkout develop
git checkout -b feature/my-new-idea
```

**2. 记录实验结果**
复制 `experiments/_TEMPLATE/README.md` 到 `experiments/YYYY-MM-DD_my-new-idea/README.md` 并填写。

**3. 实验成功，合并代码**
```bash
git checkout develop
git merge feature/my-new-idea
# 只有在非常确定的情况下才推送到 develop，保持 develop 相对整洁
```

**4. 发布基线 (里程碑)**
```bash
git checkout main
git merge develop
git tag -a v0.1.0 -m "Baseline with initial features"
git push origin main --tags
```

## ⚠️ 注意事项

* `runs/` 和 `datasets/` 目录已被 git 忽略，请勿强制提交。
* 实验的权重文件 (`.pt`) 不要提交到 git，请使用外部存储或网盘备份。
