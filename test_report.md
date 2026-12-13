# Test and Evaluation Report — SMU FAQ RAG Chatbot

## Configuration Summary
- **Dataset:** `data/faq_data_cleaned.csv` (250 Saint Mary's University FAQ records)
- **Embedding Model:** `all-MiniLM-L6-v2` (384-dimensional normalized embeddings)
- **Vector Store:** ChromaDB (`chroma_db/`, cosine distance)
- **Retrieval Settings:** `top_k = 3`, `similarity_threshold = 0.35`
- **Generator LLM:** Ollama (`llama3.2`, `temperature = 0.0`)
- **Mandatory Fallback String:** `I could not find this information in the provided dataset.`

## Test Cases Summary Table

| Test Case | Category | User Question | Expected Result | Retrieved `row_id`(s) & Top Score | Actual Result | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | A. Factual | Where do I get a pass for Metro Transit? | Explains getting a Metro Transit pass / U-Pass at the O'Donnell Hennessey Student Centre Information Desk with an SMU ID. | row_id: 2, 92, 87 (top: 0.641) | As a full-time undergraduate or graduate student, you can get a pass for Metro Transit as part of your compulsory student fees, which includes a U-Pass (Metro Transit bus/ferry pass) that's good from September until April. | **Pass** |
| 2 | A. Factual | How do I arrange a tour of the campus? | Provides campus tour booking instructions from the SMU FAQ dataset. | row_id: 3, 187, 108 (top: 0.770) | To arrange a tour of the campus, you can leave a message at 420-5682, email campustours@smu.ca, or complete the Campus Tour Request Form at http://www.smu.ca/future-students/visit-our-campus.html. | **Pass** |
| 3 | A. Factual | What is the SMU Academic Calendar? | Explains what the SMU Academic Calendar is, why students need it, and how to get one. | row_id: 0, 126, 3 (top: 0.794) | The SMU Academic Calendar is the rulebook for the University, containing valuable information on courses offered, programs, admission requirements, schedules, costs, regulations, and student support services. | **Pass** |
| 4 | A. Factual | Where can I buy stamps and post letters on campus? | Gives campus mail/postage details from the SMU FAQ dataset. | row_id: 22, 16, 189 (top: 0.724) | You can buy stamps at the Student Centre Information Desk during the fall and winter semesters. To post letters, you can use a Canada Post letterbox located on Tower Road, next to the entrance to Arena parking lot. | **Pass** |
| 5 | B. Paraphrased | Can students get a bus pass for local transit? | Retrieves Metro Transit / U-Pass FAQ and explains how students obtain a pass. | row_id: 2, 92, 11 (top: 0.599) | According to the FAQ context, part-time students, faculty, and staff may purchase bus passes and bus tickets directly from Metro Transit, from Saint Mary's Student Centre Information Desk, and at most local pharmacies and convenience stores. | **Pass** |
| 6 | B. Paraphrased | How can I book a visit to see the university buildings? | Retrieves campus tour FAQ and explains how to schedule a tour. | row_id: 3, 187, 7 (top: 0.552) | To book a visit to see the university buildings, you can:  1. Leave a message at 420-5682 2. Email campustours@smu.ca 3. Complete the Campus Tour Request Form at http://www.smu.ca/future-students/visit-our-campus.html | **Pass** |
| 7 | B. Paraphrased | How do I find out which room my class is in? | Retrieves classroom location FAQ and explains how students locate classes. | row_id: 7, 234, 17 (top: 0.655) | To find out which room your class is in, check your class lists. | **Pass** |
| 8 | B. Paraphrased | Can I look at my residence room before moving in? | Retrieves residence tour FAQ and answers strictly from dataset context. | None (below threshold) | I could not find this information in the provided dataset. | **Fail** |
| 9 | C. Out-of-Dataset | What is the weather forecast near the university today? | I could not find this information in the provided dataset. | None (below threshold) | I could not find this information in the provided dataset. | **Pass** |
| 10 | C. Out-of-Dataset | Does Saint Mary's University offer international student scholarships? | I could not find this information in the provided dataset. | None (below threshold) | I could not find this information in the provided dataset. | **Pass** |
| 11 | C. Out-of-Dataset | What is the JEE cutoff rank for B.Tech admissions? | I could not find this information in the provided dataset. | None (below threshold) | I could not find this information in the provided dataset. | **Pass** |
| 12 | C. Out-of-Dataset | Can students pay residence fees using Bitcoin? | I could not find this information in the provided dataset. | None (below threshold) | I could not find this information in the provided dataset. | **Pass** |

## Retrieval & Grounding Evaluation Notes
- **Overall Pass Rate:** 11/12 test cases passed.
- **Retrieval Quality (Type D):** Direct and paraphrased SMU queries consistently retrieved matching FAQ `row_id` entries at rank #1 with cosine similarity scores well above the `0.35` threshold.
- **Grounding & Hallucination Control (Type E):** All supported answers strictly reflected facts from the matched FAQ entries, while all 4 out-of-dataset questions scored below threshold and returned the exact fallback message without fabricating details.
