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
    
    # Web Fetch 目标URL - 用于直接网页抓取
    # 纯 Web Fetch 模式：抓取以下所有 URL，不使用 kimi_search API
    "web_fetch_urls": [
        # === 德国 (Germany) ===
        # EURAXESS - 欧盟官方平台，覆盖多国
        {"name": "EURAXESS Germany", "url": "https://euraxess.ec.europa.eu/jobs/search?keywords=postdoc+hpc+gpu&country=DE", "extractor": "euraxess"},
        {"name": "EURAXESS Switzerland", "url": "https://euraxess.ec.europa.eu/jobs/search?keywords=postdoc+hpc+gpu&country=CH", "extractor": "euraxess"},
        {"name": "EURAXESS Netherlands", "url": "https://euraxess.ec.europa.eu/jobs/search?keywords=postdoc+hpc+gpu&country=NL", "extractor": "euraxess"},
        
        # Max Planck Institutes
        {"name": "MPI Informatics", "url": "https://www.mpi-inf.mpg.de/career/job-openings", "extractor": "generic"},
        {"name": "MPI-SWS", "url": "https://www.mpi-sws.org/jobs/", "extractor": "generic"},
        {"name": "MPI-MF (Martinsried)", "url": "https://www.biophys.mpg.de/en/career.html", "extractor": "generic"},
        
        # 德国顶尖高校
        {"name": "RWTH Aachen", "url": "https://www.rwth-aachen.de/go/id/bkrs", "extractor": "generic"},
        {"name": "TU Munich (TUM)", "url": "https://www.tum.de/en/working-at-tum/job-opportunities", "extractor": "generic"},
        {"name": "KIT Karlsruhe", "url": "https://www.kit.edu/english/jobs.php", "extractor": "generic"},
        {"name": "TU Berlin", "url": "https://www.tu.berlin/en/jobs/", "extractor": "generic"},
        {"name": "TU Darmstadt", "url": "https://www.tu-darmstadt.de/universitaet/stellenangebote", "extractor": "generic"},
        
        # 德国超算中心
        {"name": "FZ Juelich", "url": "https://www.fz-juelich.de/en/careers/jobs", "extractor": "generic"},
        {"name": "LRZ Munich", "url": "https://www.lrz.de/wir/jobs/", "extractor": "generic"},
        {"name": "HLRS Stuttgart", "url": "https://www.hlrs.de/jobs", "extractor": "generic"},
        {"name": "DKRZ Hamburg", "url": "https://www.dkrz.de/en/jobs", "extractor": "generic"},
        
        # === 瑞士 (Switzerland) ===
        {"name": "ETH Zurich", "url": "https://inf.ethz.ch/jobs/positions.html", "extractor": "generic"},
        {"name": "EPFL", "url": "https://www.epfl.ch/about/work/", "extractor": "generic"},
        {"name": "CSCS (Swiss Supercomputing)", "url": "https://www.cscs.ch/jobs/", "extractor": "generic"},
        {"name": "University of Zurich", "url": "https://www.uzh.ch/en/jobs.html", "extractor": "generic"},
        
        # === 荷兰 (Netherlands) ===
        {"name": "CWI Amsterdam", "url": "https://www.cwi.nl/en/career/vacancies/", "extractor": "generic"},
        {"name": "TU Delft", "url": "https://www.tudelft.nl/en/about-tu-delft/working-at-tu-delft/vacancies", "extractor": "generic"},
        {"name": "TU Eindhoven", "url": "https://jobs.tue.nl/en/vacancies.html", "extractor": "generic"},
        {"name": "University of Amsterdam", "url": "https://vacatures.uva.nl/UvA/search/?createNewAlert=false&q=&optionsFacetsDD_department=&optionsFacetsDD_shifttype=&optionsFacetsDD_facility=&optionsFacetsDD_city=", "extractor": "generic"},
        {"name": "SURF (Dutch e-Science)", "url": "https://www.surf.nl/en/work-at-surf", "extractor": "generic"},
        
        # === 奥地利 (Austria) ===
        {"name": "TU Wien", "url": "https://jobs.tuwien.ac.at/Search/Result", "extractor": "generic"},
        {"name": "University of Vienna", "url": "https://jobs.univie.ac.at/en/", "extractor": "generic"},
        {"name": "JKU Linz", "url": "https://www.jku.at/en/about-us/vacancies-at-the-jku/", "extractor": "generic"},
        
        # === 比利时 (Belgium) ===
        {"name": "KU Leuven", "url": "https://www.kuleuven.be/personeel/jobsite/jobs", "extractor": "generic"},
        {"name": "imec", "url": "https://www.imec-int.com/en/careers/vacancies", "extractor": "generic"},
        {"name": "Ghent University", "url": "https://www.ugent.be/en/work", "extractor": "generic"},
        
        # === 法国 (France) ===
        {"name": "INRIA", "url": "https://www.inria.fr/en/job-offers", "extractor": "generic"},
        {"name": "Paris-Saclay", "url": "https://www.universite-paris-saclay.fr/en/vacancies", "extractor": "generic"},
        {"name": "Sorbonne University", "url": "https://www.sorbonne-universite.fr/en/work-sorbonne-university", "extractor": "generic"},
        {"name": "Ecole Polytechnique", "url": "https://www.polytechnique.edu/en/jobs", "extractor": "generic"},
        {"name": "GENCI (French HPC)", "url": "https://www.genci.fr/en/news-and-events/job-offers", "extractor": "generic"},
        
        # === 北欧 (Nordic) ===
        {"name": "DTU Denmark", "url": "https://www.dtu.dk/english/about/job-and-career/vacant-positions", "extractor": "generic"},
        {"name": "KTH Sweden", "url": "https://www.kth.se/en/om/work-at-kth", "extractor": "generic"},
        {"name": "NTNU Norway", "url": "https://www.ntnu.edu/vacancies", "extractor": "generic"},
        {"name": "Chalmers Sweden", "url": "https://www.chalmers.se/en/about-chalmers/work-at-chalmers/vacancies/", "extractor": "generic"},
        {"name": "Aalto Finland", "url": "https://www.aalto.fi/en/aalto-university/careers", "extractor": "generic"},
        
        # === 英国 (UK) ===
        {"name": "Cambridge University", "url": "https://www.jobs.cam.ac.uk/", "extractor": "generic"},
        {"name": "Imperial College", "url": "https://www.imperial.ac.uk/jobs/", "extractor": "generic"},
        {"name": "Oxford University", "url": "https://my.corehr.com/pls/uoxrecruit/erq_search_package.search_form?p_company=1&p_internal_external=E", "extractor": "generic"},
        {"name": "Edinburgh University", "url": "https://www.jobs.ed.ac.uk/", "extractor": "generic"},
        {"name": "UCL", "url": "https://jobs.ucl.ac.uk/", "extractor": "generic"},
        {"name": "ARCHER2 (UK HPC)", "url": "https://www.archer2.ac.uk/about/vacancies.html", "extractor": "generic"},
        
        # === 奖学金 & 项目 ===
        {"name": "Humboldt Fellowship", "url": "https://www.humboldt-foundation.de/en/apply/sponsorship-programmes/humboldt-research-fellowship", "extractor": "generic"},
        {"name": "Max Planck Postdoc", "url": "https://www.mpg.de/en/max-planck-postdoc-program", "extractor": "generic"},
        {"name": "Marie Curie Fellowships", "url": "https://marie-sklodowska-curie-actions.ec.europa.eu/", "extractor": "generic"},
        {"name": "DAAD Scholarship", "url": "https://www.daad.de/en/study-and-research-in-germany/scholarships/", "extractor": "generic"},
        
        # === 综合平台 ===
        {"name": "Academic Positions EU", "url": "https://academicpositions.com/jobs/country/germany/", "extractor": "generic"},
        {"name": "Nature Careers", "url": "https://www.nature.com/naturecareers/jobs", "extractor": "generic"},
        {"name": "Science Careers", "url": "https://www.science.org/careers", "extractor": "generic"},
        {"name": "Times Higher Ed", "url": "https://www.timeshighereducation.com/unijobs/listings/", "extractor": "generic"},
        {"name": "EuroScienceJobs", "url": "https://www.eurosciencejobs.com/", "extractor": "generic"},
    ],
    
    # 搜索参数
    "results_per_query": 5,
    "min_match_score": 5,  # 最低匹配分数
    "timeout_seconds": 30,
    "web_fetch_delay": 2.0,  # web fetch 间隔（秒）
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
