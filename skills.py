"""Skill and job-role datasets used by the resume analyzer.

The lists are intentionally simple Python data structures so beginners can
extend the project during demos without needing a database.
"""

GENERAL_SKILLS = [
    "python", "java", "javascript", "typescript", "c++", "c#", "sql", "html",
    "css", "react", "node.js", "flask", "django", "fastapi", "rest api",
    "git", "github", "docker", "kubernetes", "aws", "azure", "gcp",
    "machine learning", "deep learning", "nlp", "computer vision",
    "data analysis", "excel", "power bi", "tableau", "statistics",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "figma", "wireframing", "prototyping", "ui design", "ux research",
    "cyber security", "network security", "linux", "penetration testing",
    "communication", "leadership", "problem solving", "teamwork",
    "devops", "ci/cd", "jenkins", "terraform", "ansible", "prometheus",
    "grafana", "ec2", "s3", "lambda", "iam", "cloudformation", "vpc",
    "flutter", "dart", "android", "kotlin", "swift", "firebase",
    "mongodb", "postgresql", "redis", "graphql", "next.js", "tailwind",
    "sap", "abap", "s4hana", "blockchain", "solidity", "web3",
    "ethereum", "data engineering", "spark", "hadoop", "airflow", "etl",
    "prompt engineering", "generative ai", "rag", "langchain",
    "ethical hacking", "routing", "switching", "ccna",
]

CUSTOM_ROLE_EXAMPLES = [
    "AWS Cloud Engineer", "DevOps Engineer", "Full Stack Developer",
    "Flutter Developer", "Machine Learning Engineer", "Prompt Engineer",
    "Generative AI Engineer", "Android Developer", "Data Engineer",
    "Blockchain Developer", "UI Developer", "Backend Developer",
    "SAP Consultant", "Ethical Hacker", "Networking Engineer",
]

DOMAIN_SKILL_MAP = {
    "aws": ["aws", "ec2", "s3", "lambda", "iam", "vpc", "cloudformation", "docker", "kubernetes", "linux"],
    "cloud": ["aws", "azure", "gcp", "docker", "kubernetes", "terraform", "linux", "network security"],
    "devops": ["devops", "ci/cd", "docker", "kubernetes", "jenkins", "terraform", "ansible", "prometheus", "grafana", "linux"],
    "full stack": ["html", "css", "javascript", "react", "node.js", "rest api", "sql", "mongodb", "git", "docker"],
    "frontend": ["html", "css", "javascript", "typescript", "react", "next.js", "tailwind", "responsive design", "accessibility"],
    "ui developer": ["html", "css", "javascript", "react", "ui design", "accessibility", "responsive design", "figma"],
    "backend": ["python", "java", "node.js", "flask", "django", "fastapi", "rest api", "sql", "postgresql", "redis", "docker"],
    "flutter": ["flutter", "dart", "firebase", "android", "mobile development", "rest api", "git", "ui design"],
    "android": ["android", "kotlin", "java", "firebase", "mobile development", "rest api", "git", "ui design"],
    "machine learning": ["python", "machine learning", "deep learning", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "statistics"],
    "prompt": ["prompt engineering", "generative ai", "llm", "rag", "langchain", "python", "nlp", "vector database"],
    "generative ai": ["generative ai", "llm", "prompt engineering", "rag", "langchain", "vector database", "python", "fastapi"],
    "data engineer": ["python", "sql", "data engineering", "spark", "hadoop", "airflow", "etl", "aws", "docker"],
    "blockchain": ["blockchain", "solidity", "web3", "ethereum", "javascript", "typescript", "security", "git"],
    "sap": ["sap", "abap", "s4hana", "sql", "business analysis", "erp", "communication"],
    "ethical hacker": ["ethical hacking", "penetration testing", "linux", "network security", "vulnerability assessment", "python", "siem"],
    "networking": ["routing", "switching", "network security", "linux", "firewall", "ccna", "cloud security"],
    "cyber": ["cyber security", "network security", "linux", "penetration testing", "incident response", "siem", "cloud security"],
    "data": ["python", "sql", "excel", "statistics", "data analysis", "power bi", "tableau", "pandas"],
}

TRENDING_RECOMMENDATIONS = {
    "aws": ["EC2", "S3", "Lambda", "IAM", "VPC", "CloudWatch"],
    "devops": ["Docker", "Kubernetes", "Terraform", "Jenkins", "Prometheus", "Grafana"],
    "data": ["Pandas", "NumPy", "Power BI", "Tableau", "dbt", "Airflow"],
    "ai": ["LLMs", "RAG", "LangChain", "Vector Databases", "Prompt Engineering"],
    "web": ["React", "Next.js", "TypeScript", "Tailwind CSS", "Node.js"],
    "mobile": ["Flutter", "Dart", "Kotlin", "Firebase", "App Store deployment"],
    "security": ["SIEM", "Burp Suite", "Nmap", "Linux", "Incident Response"],
}

JOB_ROLES = {
    "Data Scientist": {
        "skills": [
            "python", "sql", "statistics", "machine learning", "deep learning",
            "pandas", "numpy", "scikit-learn", "tensorflow", "data visualization",
            "excel", "power bi", "tableau", "nlp",
        ],
        "certifications": [
            "Google Advanced Data Analytics", "IBM Data Science Professional Certificate",
            "Microsoft Power BI Data Analyst", "AWS Machine Learning Specialty",
        ],
        "companies": ["Fractal", "Mu Sigma", "Google", "Amazon", "TCS AI"],
        "projects": [
            "Customer churn prediction dashboard",
            "End-to-end recommendation system",
            "NLP sentiment analysis on product reviews",
        ],
    },
    "Web Developer": {
        "skills": [
            "html", "css", "javascript", "typescript", "react", "node.js",
            "rest api", "git", "github", "responsive design", "sql", "flask",
            "django", "docker",
        ],
        "certifications": [
            "Meta Front-End Developer", "freeCodeCamp Responsive Web Design",
            "AWS Cloud Practitioner", "MongoDB Developer Associate",
        ],
        "companies": ["Zoho", "Freshworks", "Shopify", "Infosys", "Wipro"],
        "projects": [
            "Full-stack ecommerce application",
            "Portfolio CMS with admin dashboard",
            "Realtime chat application with authentication",
        ],
    },
    "Software Engineer": {
        "skills": [
            "java", "python", "c++", "data structures", "algorithms", "sql",
            "system design", "git", "rest api", "docker", "testing", "linux",
            "cloud computing",
        ],
        "certifications": [
            "Oracle Java Certification", "AWS Developer Associate",
            "Meta Back-End Developer", "Google Associate Cloud Engineer",
        ],
        "companies": ["Microsoft", "Amazon", "Google", "Oracle", "Accenture"],
        "projects": [
            "Scalable URL shortener",
            "Task queue with worker processing",
            "Microservice-based inventory system",
        ],
    },
    "UI/UX Designer": {
        "skills": [
            "figma", "wireframing", "prototyping", "ui design", "ux research",
            "user testing", "design systems", "accessibility", "html", "css",
            "interaction design",
        ],
        "certifications": [
            "Google UX Design Professional Certificate", "Nielsen Norman UX Certification",
            "Interaction Design Foundation UX Courses", "Adobe Certified Professional",
        ],
        "companies": ["Adobe", "Zomato", "Swiggy", "PhonePe", "Flipkart"],
        "projects": [
            "Mobile banking app redesign",
            "Accessible design system",
            "Food delivery checkout usability case study",
        ],
    },
    "Data Analyst": {
        "skills": [
            "sql", "excel", "power bi", "tableau", "python", "statistics",
            "data cleaning", "data visualization", "pandas", "dashboard",
            "business intelligence",
        ],
        "certifications": [
            "Google Data Analytics", "Microsoft Power BI Data Analyst",
            "Tableau Desktop Specialist", "IBM Data Analyst",
        ],
        "companies": ["Deloitte", "EY", "KPMG", "Tiger Analytics", "Capgemini"],
        "projects": [
            "Sales KPI dashboard",
            "Customer segmentation analysis",
            "Automated Excel reporting pipeline",
        ],
    },
    "AI Engineer": {
        "skills": [
            "python", "machine learning", "deep learning", "nlp", "computer vision",
            "tensorflow", "pytorch", "fastapi", "docker", "aws", "vector database",
            "llm", "prompt engineering",
        ],
        "certifications": [
            "DeepLearning.AI Machine Learning Specialization",
            "AWS Machine Learning Specialty", "Microsoft Azure AI Engineer",
            "TensorFlow Developer Certificate",
        ],
        "companies": ["OpenAI", "NVIDIA", "Microsoft AI", "Google DeepMind", "Hugging Face"],
        "projects": [
            "AI chatbot with retrieval augmented generation",
            "Computer vision defect detector",
            "LLM-powered document summarizer",
        ],
    },
    "Cyber Security": {
        "skills": [
            "cyber security", "network security", "linux", "penetration testing",
            "python", "incident response", "risk assessment", "firewall",
            "vulnerability assessment", "siem", "cloud security",
        ],
        "certifications": [
            "CompTIA Security+", "Certified Ethical Hacker",
            "Cisco CyberOps Associate", "Google Cybersecurity Certificate",
        ],
        "companies": ["Palo Alto Networks", "CrowdStrike", "Cisco", "TCS Cybersecurity", "IBM Security"],
        "projects": [
            "Vulnerability scanner report",
            "Phishing detection prototype",
            "SIEM alert triage playbook",
        ],
    },
}

WEAK_ACTION_WORDS = {
    "worked": "engineered",
    "did": "delivered",
    "made": "built",
    "helped": "collaborated",
    "responsible": "owned",
    "handled": "managed",
    "used": "implemented",
    "learned": "mastered",
}

STRONG_ACTION_WORDS = [
    "achieved", "architected", "automated", "built", "created", "delivered",
    "designed", "developed", "engineered", "improved", "increased", "launched",
    "led", "managed", "optimized", "reduced", "shipped", "streamlined",
]
