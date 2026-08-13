# Small labeled test set: each pair has resume text, JD text,
# and manually annotated "ground truth" skills that SHOULD match.
# This ground truth is what we compare both methods against.

TEST_PAIRS = [
    {
        "id": 1,
        "resume_text": "Experienced Java developer with Spring Boot and React. Built REST APIs and deployed using Docker on AWS. Strong in data structures and algorithms.",
        "jd_text": "Looking for a backend engineer skilled in Java, Spring Boot, REST API design, and cloud deployment (AWS/Docker).",
        "ground_truth_matched_skills": ["java", "spring boot", "rest api", "docker", "aws"]
    },
    {
        "id": 2,
        "resume_text": "Frontend developer specializing in React, JavaScript, HTML, and CSS. Experience with Git and Agile workflows.",
        "jd_text": "We need a frontend engineer with strong React and JavaScript skills, familiar with Git and Agile development.",
        "ground_truth_matched_skills": ["react", "javascript", "git", "agile"]
    },
    {
        "id": 3,
        "resume_text": "Data scientist with experience in Python, pandas, numpy, and scikit-learn. Built machine learning models for prediction tasks.",
        "jd_text": "Seeking a data scientist proficient in Python, machine learning, and data analysis libraries like pandas.",
        "ground_truth_matched_skills": ["python", "pandas", "machine learning"]
    },
    {
        "id": 4,
        "resume_text": "DevOps engineer with expertise in Docker, Kubernetes, Jenkins, and CI/CD pipelines. AWS certified.",
        "jd_text": "Hiring a DevOps engineer skilled in Docker, Kubernetes, and CI/CD automation. AWS experience preferred.",
        "ground_truth_matched_skills": ["docker", "kubernetes", "ci/cd", "aws"]
    },
    {
        "id": 5,
        "resume_text": "Full-stack developer using Node.js, Express, MongoDB, and React. Built and deployed several web applications.",
        "jd_text": "Full-stack role requiring Node.js, Express, and MongoDB experience, with React as a plus.",
        "ground_truth_matched_skills": ["node.js", "express", "mongodb", "react"]
    },
]