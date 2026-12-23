\# AuraDesk AI 🤖

\### AI-Powered Customer Support Automation System



AuraDesk AI is an intelligent customer support system that uses machine learning to classify customer messages, predict ticket priorities, and assist support agents with context-specific suggested responses.



The project combines machine learning, backend API development, database management, and frontend development to create a complete customer support workflow.



\---



\## 🚀 Project Overview



AuraDesk AI aims to improve customer support operations by automating ticket classification and prioritization while assisting human agents in responding to customer queries.



The system processes customer messages, predicts their category and priority, generates suggested responses, and stores conversations for support agents to manage.



\## 🧠 Data Preparation \& Preprocessing



The project uses the Bitext Customer Support dataset.



\*\*Dataset statistics:\*\*

\- Original records: 26,872

\- Cleaned records: 24,635



\*\*Data preparation steps:\*\*

\- Dataset exploration and statistical analysis

\- Duplicate detection and removal

\- Text cleaning and preprocessing

\- Category and intent analysis

\- Word-frequency analysis

\- TF-IDF feature extraction



These steps prepared the customer-support text data for machine-learning experiments.



\## 🤖 Machine Learning \& Model Training



AuraDesk AI includes machine-learning models for customer-support category classification and ticket priority prediction.



\### Ticket Priority Classification



Tickets are classified into four priority levels:



\- 🔴 Critical

\- 🟠 High

\- 🟡 Medium

\- 🟢 Low



Three supervised machine-learning algorithms were trained and evaluated using Python and Scikit-learn:



1\. Naive Bayes

2\. Decision Tree

3\. Random Forest



\### Model Evaluation Results



| Model | Accuracy | Macro F1 |

|---|---:|---:|

| Naive Bayes | 96.41% | 96.39% |

| Decision Tree | 97.44% | 97.47% |

| Random Forest | 96.92% | 97.11% |



\*\*Best-performing model:\*\* Decision Tree, based on the reported test-set results.



\### Trained Models



The trained model files are stored in the `models/` directory:



\- `category\_classifier.joblib`

\- `priority\_classifier.joblib`



\## ✨ Key Features



\- \*\*Automatic Ticket Classification:\*\* Identifies the category of incoming customer messages.

\- \*\*Priority Prediction:\*\* Assigns Critical, High, Medium, or Low priority.

\- \*\*AI Reply Assistant:\*\* Generates context-specific suggested responses.

\- \*\*Human-in-the-Loop:\*\* Support agents review suggested responses before sending them.

\- \*\*Ticket Management:\*\* Manage customer conversations and update ticket statuses.

\- \*\*Customer Management:\*\* View and organize customer records.

\- \*\*Conversation History:\*\* Stores customer messages and agent replies.

\- \*\*Analytics Dashboard:\*\* Displays ticket statistics, priorities, statuses, and categories.



\## ⚙️ Technology Stack



| Area | Technologies |

|---|---|

| Programming Language | Python |

| Machine Learning | Scikit-learn |

| Feature Extraction | TF-IDF |

| Model Serialization | Joblib |

| Backend | FastAPI |

| Frontend | React, Vite |

| Styling | Tailwind CSS |

| Database | PostgreSQL |

| ORM | SQLAlchemy |



\## 🏗️ Project Structure



```text

AuraDesk-AI/

│

├── data/

│   ├── raw/

│   └── processed/

│

├── frontend/

│   ├── public/

│   ├── src/

│   ├── package.json

│   └── package-lock.json

│

├── models/

│   ├── category\_classifier.joblib

│   └── priority\_classifier.joblib

│

├── notebooks/

├── results/

├── src/

│

├── main.py

├── models.py

├── database.py

├── requirements.txt

├── .gitignore

└── README.md

```



\*Note: This is a simplified overview of the project structure.\*



\## 🔄 System Workflow



1\. Customer submits a support request.

2\. Backend receives and validates the message.

3\. Machine-learning models classify the message and predict its priority.

4\. The response assistant generates a suggested reply.

5\. Ticket information and conversation history are stored in PostgreSQL.

6\. Support agents review and send suggested replies.

7\. Dashboard analytics display support performance and ticket statistics.



\## 💻 Installation \& Setup



\### 1. Clone the Repository



```bash

git clone https://github.com/YOUR\_USERNAME/AuraDesk-AI.git

cd AuraDesk-AI

```



\### 2. Set Up the Backend



Create and activate a Python virtual environment:



```bash

python -m venv venv

```



Windows:



```bash

venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Configure your PostgreSQL database connection according to the application's database configuration.



Start the backend:



```bash

uvicorn main:app --reload

```



Backend API documentation:



```text

http://127.0.0.1:8000/docs

```



\### 3. Set Up the Frontend



Open a separate terminal:



```bash

cd frontend

npm install

npm run dev

```



Open the local URL displayed by Vite in your terminal.



\## 📊 Project Highlights



AuraDesk AI demonstrates practical experience in:



\- Natural Language Processing (NLP)

\- Text preprocessing and feature extraction

\- Supervised machine learning

\- Model training and evaluation

\- REST API development

\- Relational database integration

\- Full-stack application development

\- AI-assisted customer support workflows



\## 🔮 Future Improvements



\- Advanced conversational AI integration

\- Improved response personalization

\- Additional model evaluation and optimization

\- More detailed support analytics

\- Automated ticket assignment



\## 👨‍💻 Developer



\*\*Muhammad Haris Mehmood\*\*



AI \& Full-Stack Development



GitHub: https://github.com/harismehmood20



LinkedIn: https://www.linkedin.com/in/muhammad-haris-mehmood-0880962a4/



\---



\*\*AuraDesk AI — Turning customer-support data into intelligent support workflows.\*\* 🚀

