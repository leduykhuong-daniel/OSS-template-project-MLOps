# Tổng quan 10 Models trong Credit Workflow

## Danh sách Models

### 1. Credit Scoring Model
- **Stage**: Underwriting
- **Type**: Classification
- **Mục đích**: Đánh giá điểm tín dụng ban đầu cho khách hàng
- **Input**: Thông tin khách hàng, lịch sử tín dụng
- **Output**: Credit score hoặc approval status
- **Dependencies**: Không
- **Config**: `config/models/credit_scoring_config.yaml`

### 2. Fraud Detection Model
- **Stage**: Underwriting
- **Type**: Classification
- **Mục đích**: Phát hiện gian lận trong đơn xin vay
- **Input**: Application data, device info, IP data
- **Output**: Fraud probability
- **Dependencies**: Không
- **Config**: `config/models/fraud_detection_config.yaml`

### 3. Income Verification Model
- **Stage**: Verification
- **Type**: Regression
- **Mục đích**: Xác minh và dự đoán thu nhập khách hàng
- **Input**: Employment info, credit score, education
- **Output**: Verified income amount
- **Dependencies**: credit_scoring
- **Config**: `config/models/income_verification_config.yaml`

### 4. Loan Amount Recommendation Model
- **Stage**: Underwriting
- **Type**: Regression
- **Mục đích**: Đề xuất hạn mức vay phù hợp
- **Input**: Credit score, income, loan purpose
- **Output**: Recommended loan amount
- **Dependencies**: credit_scoring, income_verification
- **Config**: `config/models/loan_amount_recommendation_config.yaml`

### 5. Interest Rate Prediction Model
- **Stage**: Pricing
- **Type**: Regression
- **Mục đích**: Dự đoán lãi suất cho khoản vay
- **Input**: Credit score, loan amount, market rates
- **Output**: Interest rate (APR)
- **Dependencies**: credit_scoring, loan_amount_recommendation
- **Config**: `config/models/interest_rate_prediction_config.yaml`

### 6. Default Probability Model
- **Stage**: Risk Assessment
- **Type**: Classification
- **Mục đích**: Dự đoán xác suất vỡ nợ của khách hàng
- **Input**: Credit score, loan terms, payment history
- **Output**: Default probability
- **Dependencies**: credit_scoring, loan_amount_recommendation
- **Config**: `config/models/default_probability_config.yaml`

### 7. Customer Segmentation Model
- **Stage**: Marketing
- **Type**: Clustering
- **Mục đích**: Phân khúc khách hàng theo đặc điểm
- **Input**: Customer demographics, behavior data
- **Output**: Customer segment/cluster
- **Dependencies**: Không
- **Config**: `config/models/customer_segmentation_config.yaml`

### 8. Early Warning System Model
- **Stage**: Monitoring
- **Type**: Classification
- **Mục đích**: Cảnh báo sớm về rủi ro vỡ nợ
- **Input**: Payment behavior, account status
- **Output**: Early warning flag
- **Dependencies**: default_probability
- **Config**: `config/models/early_warning_config.yaml`

### 9. Collection Strategy Model
- **Stage**: Collection
- **Type**: Classification
- **Mục đích**: Đề xuất chiến lược thu hồi nợ
- **Input**: Days past due, outstanding amount, customer response
- **Output**: Collection strategy (soft/medium/hard/legal)
- **Dependencies**: early_warning
- **Config**: `config/models/collection_strategy_config.yaml`

### 10. Customer Lifetime Value Model
- **Stage**: Analytics
- **Type**: Regression
- **Mục đích**: Dự đoán giá trị khách hàng trọn đời
- **Input**: Customer segment, transaction history, retention
- **Output**: Customer lifetime value
- **Dependencies**: customer_segmentation
- **Config**: `config/models/customer_lifetime_value_config.yaml`

## Workflow Dependencies

```
Credit Scoring ──┐
                  ├──> Income Verification ──┐
Fraud Detection   │                           │
                  │                           ├──> Loan Amount Recommendation ──┐
                  │                           │                                   │
                  │                           │                                   ├──> Interest Rate Prediction
                  │                           │                                   │
                  │                           │                                   └──> Default Probability ──> Early Warning ──> Collection Strategy
                  │                           │
Customer Segmentation ───────────────────────────────────────────────────────────────────> Customer Lifetime Value
```

## Training Order

1. **Independent Models** (có thể train song song):
   - Credit Scoring
   - Fraud Detection
   - Customer Segmentation

2. **Dependent Models** (train sau):
   - Income Verification (sau Credit Scoring)
   - Loan Amount Recommendation (sau Credit Scoring, Income Verification)
   - Interest Rate Prediction (sau Credit Scoring, Loan Amount Recommendation)
   - Default Probability (sau Credit Scoring, Loan Amount Recommendation)
   - Early Warning (sau Default Probability)
   - Collection Strategy (sau Early Warning)
   - Customer Lifetime Value (sau Customer Segmentation)

## Model Types Summary

- **Classification** (6 models): Credit Scoring, Fraud Detection, Default Probability, Early Warning, Collection Strategy
- **Regression** (4 models): Income Verification, Loan Amount Recommendation, Interest Rate Prediction, Customer Lifetime Value
- **Clustering** (1 model): Customer Segmentation

## Stage Distribution

- **Underwriting** (3 models): Credit Scoring, Fraud Detection, Loan Amount Recommendation
- **Verification** (1 model): Income Verification
- **Pricing** (1 model): Interest Rate Prediction
- **Risk Assessment** (1 model): Default Probability
- **Marketing** (1 model): Customer Segmentation
- **Monitoring** (1 model): Early Warning
- **Collection** (1 model): Collection Strategy
- **Analytics** (1 model): Customer Lifetime Value

