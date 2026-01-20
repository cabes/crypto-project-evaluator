# 代币经济学分析器 Docker 镜像
# 基于 Python 3.11 官方镜像

FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖（用于 matplotlib 和中文字体）
RUN apt-get update && apt-get install -y \
    fonts-noto-cjk \
    fonts-noto-cjk-extra \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# 复制 requirements.txt
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY tokenomics_analyzer.py .
COPY batch_analyzer.py .
COPY example_projects.json .

# 创建输出目录
RUN mkdir -p /app/output

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV MPLBACKEND=Agg

# 设置默认命令
CMD ["python", "tokenomics_analyzer.py"]

# 暴露端口（如果将来需要 Web 界面）
# EXPOSE 8080

# 元数据
LABEL maintainer="Manus AI"
LABEL version="1.0.0"
LABEL description="Tokenomics Analyzer - A tool for evaluating crypto projects"
