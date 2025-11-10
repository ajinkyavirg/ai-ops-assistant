sample_incidents = {
    "INC001": {
        "title": "Application server high CPU usage",
        "priority": "High",
        "category": "Performance",
        "details": "CPU usage sustained above 95% for 10 minutes."
    },
    "INC002": {
        "title": "Database connection pool exhausted",
        "priority": "Critical",
        "category": "Database",
        "details": "Application unable to obtain DB connections."
    },
    "INC003": {
        "title": "S3 bucket access denied",
        "priority": "Medium",
        "category": "Cloud Storage",
        "details": "Application receiving AccessDenied errors."
    },
    "INC004": {
        "title": "Kubernetes pod crash loop",
        "priority": "Critical",
        "category": "Kubernetes",
        "details": "Pods repeatedly entering CrashLoopBackOff."
    },
    "INC005": {
        "title": "SSL certificate expiring soon",
        "priority": "High",
        "category": "Security",
        "details": "Certificate expires in 3 days."
    }
}
