"""
Configuration for Postdoc Hunter
为 Rong Hu (HPC/GPU/张量计算/AI系统优化方向) 定制
"""

# 用户背景配置
USER_PROFILE = {
    "name": "Rong Hu",
    "background": "PhD Candidate in Computer Science at Hunan University",
    "expertise": [
        "High Performance Computing (HPC)",
        "GPU Computing (CUDA, Tensor Core)",
        "Sparse Tensor Computation",
        "Parallel Algorithms (MPI, OpenMP)",
        "AI/ML Systems Optimization (QLoRA)"
    ],
    "key_publications": [
        "TPDS 2024 - BCB-SpTC: Sparse Tensor Contraction with Tensor Core"
    ],
    "international_experience": "Visiting Researcher at University of Cologne (2024-2025)",
    "target_directions": [
        "GPU/HPC System Optimization",
        "AI/ML Systems and Efficiency",
        "Sustainable Computing/Green AI"
    ]
}

# 搜索配置
SEARCH_CONFIG = {
    # Kimi Search 查询列表 - 扩展至德国周边欧洲国家
    "kimi_queries": [
        # 德国核心搜索
        "Germany postdoc HPC GPU CUDA 2026",
        "Germany postdoc machine learning systems",
        "FZ Juelich postdoc position",
        "RWTH Aachen postdoc HPC",
        "MPI Informatics postdoc",
        "Germany postdoc sparse tensor scientific computing",
        "TUM postdoc high performance computing",
        "KIT postdoc AI algorithms",
        
        # 瑞士 (Switzerland)
        "Switzerland postdoc HPC GPU ETH Zurich",
        "Switzerland postdoc machine learning EPFL",
        "CSCS postdoc position",
        
        # 奥地利 (Austria)
        "Austria postdoc HPC GPU TU Wien",
        "Vienna postdoc high performance computing",
        
        # 荷兰 (Netherlands)
        "Netherlands postdoc HPC GPU CWI Amsterdam",
        "TU Delft postdoc machine learning systems",
        "Eindhoven postdoc parallel computing",
        
        # 比利时 (Belgium)
        "Belgium postdoc HPC KU Leuven",
        "Belgium postdoc GPU imec",
        
        # 法国 (France) - 邻国
        "France postdoc HPC GPU INRIA",
        "France postdoc machine learning Paris",
        
        # 卢森堡 (Luxembourg)
        "Luxembourg postdoc HPC",
        
        # 丹麦/瑞典/挪威 (Scandinavia)
        "Denmark postdoc HPC DTU",
        "Sweden postdoc GPU KTH",
        "Norway postdoc HPC",
        
        # 英国 (UK) - 虽非欧盟但学术联系紧密
        "UK postdoc HPC GPU Cambridge",
        "UK postdoc machine learning Imperial",
        
        # 欧洲综合搜索
        "Europe postdoc tensor computation GPU",
        "Europe postdoc efficient AI systems",
        "EURAXESS postdoc HPC GPU"
    ],
    
    # 本地爬虫目标URL - 扩展至欧洲
    "scraper_urls": [
        # 德国
        {"name": "EURAXESS Germany", "url": "https://euraxess.ec.europa.eu/jobs/search?keywords=postdoc+hpc+gpu&country=DE"},
        {"name": "Academic Positions Germany", "url": "https://academicpositions.com/find-jobs/keywords/high-performance-computing/country/germany"},
        {"name": "MPI Informatics", "url": "https://www.mpi-inf.mpg.de/career/job-openings"},
        
        # 瑞士
        {"name": "ETH Zurich", "url": "https://inf.ethz.ch/jobs/positions.html"},
        {"name": "EPFL", "url": "https://www.epfl.ch/about/work/"},
        {"name": "CSCS", "url": "https://www.cscs.ch/careers/"},
        
        # 荷兰
        {"name": "CWI Amsterdam", "url": "https://www.cwi.nl/jobs"},
        {"name": "TU Delft", "url": "https://www.tudelft.nl/en/about-tu-delft/working-at-tu-delft/search-for-jobs"},
        
        # 比利时
        {"name": "KU Leuven", "url": "https://www.kuleuven.be/personeel/jobsite/jobs"},
        
        # 综合平台
        {"name": "EURAXESS Europe", "url": "https://euraxess.ec.europa.eu/jobs/search?keywords=postdoc+hpc+gpu"},
        {"name": "Academic Positions Europe", "url": "https://academicpositions.com/find-jobs/keywords/high-performance-computing"},
    ],
    
    # 搜索参数
    "results_per_query": 5,
    "min_match_score": 5,  # 最低匹配分数
    "timeout_seconds": 30
}

# 关键词权重配置
KEYWORDS = {
    "core": {  # 权重 +3
        "hpc", "gpu", "cuda", "tensor core", "mpi", "openmp",
        "sparse tensor", "tensor computation", "parallel computing",
        "ml systems", "efficient ai", "model compression", "quantization"
    },
    "related": {  # 权重 +2
        "computer science", "algorithms", "distributed systems",
        "machine learning", "deep learning", "ai", "scientific computing"
    },
    "basic": {  # 权重 +1
        "postdoc", "postdoctoral", "researcher", "research fellow"
    }
}

# 目标机构优先级 - 扩展至欧洲
TARGET_INSTITUTIONS = {
    # 德国 (高优先级)
    "germany_high": ["FZ Jülich", "RWTH Aachen", "TU Munich", "KIT", "MPI"],
    "germany_medium": ["TU Berlin", "University of Cologne", "Saarland University"],
    
    # 瑞士 (高优先级 - HPC强国)
    "switzerland": ["ETH Zurich", "EPFL", "CSCS"],
    
    # 荷兰 (高优先级)
    "netherlands": ["CWI Amsterdam", "TU Delft", "Eindhoven University"],
    
    # 比利时
    "belgium": ["KU Leuven", "imec"],
    
    # 奥地利
    "austria": ["TU Wien", "University of Vienna"],
    
    # 法国
    "france": ["INRIA", "Sorbonne University", "Paris-Saclay"],
    
    # 北欧
    "scandinavia": ["DTU Denmark", "KTH Sweden", "NTNU Norway"],
    
    # 英国
    "uk": ["Cambridge", "Imperial College", "Oxford"],
    
    # 奖学金
    "fellowship": ["Humboldt Fellowship", "Marie Curie Fellowship", "ERC Grants"]
}

# 多维表格配置
BITABLE_CONFIG = {
    "app_token": "P6sfbB0ThazwcqsH9bzcNqBjnag",
    "table_id": "tblXpq3PNIn8VMZm",
    "url": "https://ncnx2izzi8lk.feishu.cn/base/P6sfbB0ThazwcqsH9bzcNqBjnag?table=tblXpq3PNIn8VMZm"
}

# 飞书配置
FEISHU_CONFIG = {
    "target_chat": "oc_4b34efbf8d0025c5fdb294e464c3a2fb"
}
