const { v4: uuidv4 } = require('uuid');
const { db } = require('./database/schema');

const seedCourses = () => {
  const courses = [
    {
      id: uuidv4(),
      title: "Bias Detection Fundamentals",
      description: "Learn to identify and measure bias in machine learning models using statistical tests and fairness metrics.",
      week: 1,
      order_index: 1,
      learning_objectives: "Understand statistical bias testing, disparate impact analysis, demographic parity evaluation",
      prerequisites: "Basic Python programming, elementary statistics",
      estimated_duration: 180
    },
    {
      id: uuidv4(),
      title: "Fairness Metrics Deep Dive",
      description: "Master comprehensive fairness evaluation techniques and learn when to apply different metrics.",
      week: 1,
      order_index: 2,
      learning_objectives: "Implement demographic parity, equalized odds, equality of opportunity, predictive parity",
      prerequisites: "Bias Detection Fundamentals",
      estimated_duration: 240
    },
    {
      id: uuidv4(),
      title: "Explainable AI Techniques",
      description: "Build transparent and interpretable machine learning models with feature importance and LIME-style explanations.",
      week: 2,
      order_index: 1,
      learning_objectives: "Feature importance analysis, permutation importance, partial dependence plots, local explanations",
      prerequisites: "Fairness Metrics Deep Dive",
      estimated_duration: 300
    },
    {
      id: uuidv4(),
      title: "Privacy-Preserving Machine Learning",
      description: "Implement differential privacy, k-anonymity, and federated learning to protect sensitive data.",
      week: 2,
      order_index: 2,
      learning_objectives: "Differential privacy implementation, data anonymization, federated learning simulation",
      prerequisites: "Explainable AI Techniques",
      estimated_duration: 360
    },
    {
      id: uuidv4(),
      title: "Model Documentation & Governance",
      description: "Create comprehensive model cards and establish AI governance frameworks for production systems.",
      week: 3,
      order_index: 1,
      learning_objectives: "Model card creation, compliance documentation, ethical risk assessment",
      prerequisites: "Privacy-Preserving Machine Learning",
      estimated_duration: 200
    }
  ];

  const insertCourse = (course) => {
    return new Promise((resolve, reject) => {
      const query = `INSERT INTO courses 
        (id, title, description, week, order_index, learning_objectives, prerequisites, estimated_duration)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)`;
      
      db.run(query, [
        course.id, course.title, course.description, course.week, 
        course.order_index, course.learning_objectives, course.prerequisites, course.estimated_duration
      ], function(err) {
        if (err) reject(err);
        else resolve(course.id);
      });
    });
  };

  courses.forEach(course => {
    insertCourse(course).then(courseId => {
      seedLessons(courseId, course.title);
    }).catch(console.error);
  });
};

const seedLessons = (courseId, courseTitle) => {
  let lessons = [];

  if (courseTitle.includes("Bias Detection")) {
    lessons = [
      {
        id: uuidv4(),
        course_id: courseId,
        title: "Understanding Bias in AI Systems",
        content: "Bias in AI systems can manifest in various forms - from historical bias in training data to algorithmic bias in model decisions. This lesson explores the different types of bias and their real-world impacts.",
        lesson_type: "theory",
        order_index: 1
      },
      {
        id: uuidv4(),
        course_id: courseId,
        title: "Statistical Bias Testing",
        content: "Learn to use chi-square tests and other statistical methods to detect bias in your datasets and model predictions.",
        lesson_type: "interactive",
        code_template: `import pandas as pd\nimport numpy as np\nfrom scipy.stats import chi2_contingency\n\n# Load hiring dataset\ndf = pd.read_csv('data/hiring_dataset.csv')\n\n# Perform chi-square test for gender bias\n# Your code here`,
        expected_output: "Chi-square statistic and p-value indicating bias significance",
        order_index: 2
      },
      {
        id: uuidv4(),
        course_id: courseId,
        title: "Disparate Impact Analysis",
        content: "Implement the 80% rule and other disparate impact measures to quantify discrimination in AI systems.",
        lesson_type: "hands-on",
        code_template: `# Calculate disparate impact ratio\ndef calculate_disparate_impact(df, protected_attr, outcome):\n    # Your implementation here\n    pass\n\n# Test with hiring data\nresult = calculate_disparate_impact(df, 'gender', 'hired')`,
        expected_output: "Disparate impact ratio and interpretation",
        order_index: 3
      }
    ];
  } else if (courseTitle.includes("Fairness Metrics")) {
    lessons = [
      {
        id: uuidv4(),
        course_id: courseId,
        title: "Demographic Parity Implementation",
        content: "Implement demographic parity metrics to ensure equal positive prediction rates across protected groups.",
        lesson_type: "hands-on",
        code_template: `def demographic_parity(y_pred, protected_attr):\n    # Calculate positive prediction rates by group\n    # Your implementation here\n    pass`,
        expected_output: "Demographic parity scores by group",
        order_index: 1
      }
    ];
  } else if (courseTitle.includes("Explainable AI")) {
    lessons = [
      {
        id: uuidv4(),
        course_id: courseId,
        title: "Feature Importance Analysis",
        content: "Learn to interpret model decisions through feature importance and permutation importance techniques.",
        lesson_type: "interactive",
        code_template: `from sklearn.ensemble import RandomForestClassifier\nfrom sklearn.inspection import permutation_importance\n\n# Train model and analyze feature importance\n# Your code here`,
        expected_output: "Feature importance rankings and visualizations",
        order_index: 1
      }
    ];
  }

  lessons.forEach(lesson => {
    const query = `INSERT INTO lessons 
      (id, course_id, title, content, lesson_type, code_template, expected_output, order_index)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?)`;
    
    db.run(query, [
      lesson.id, lesson.course_id, lesson.title, lesson.content,
      lesson.lesson_type, lesson.code_template, lesson.expected_output, lesson.order_index
    ], function(err) {
      if (err) {
        console.error('Error inserting lesson:', err);
      }
    });
  });
};

const seedDatabase = () => {
  console.log('Seeding database with course data...');
  seedCourses();
  console.log('Database seeding completed');
};

module.exports = { seedDatabase };