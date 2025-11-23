# Tổng quan 10 Models trong Insurance Digital Workflow

## Danh sách Models

### 1. Risk Assessment Model
- **Stage**: Underwriting
- **Type**: Classification
- **Mục đích**: Đánh giá mức độ rủi ro của khách hàng khi mua bảo hiểm
- **Input**: Thông tin khách hàng, lịch sử bảo hiểm, health records
- **Output**: Risk level (low, medium, high, very high)
- **Dependencies**: Không
- **Config**: `config/models/risk_assessment_config.yaml`

### 2. Fraud Detection Model
- **Stage**: Underwriting
- **Type**: Classification
- **Mục đích**: Phát hiện gian lận trong đơn đăng ký bảo hiểm
- **Input**: Application data, device info, historical patterns
- **Output**: Fraud probability
- **Dependencies**: Không
- **Config**: `config/models/fraud_detection_config.yaml`

### 3. Premium Calculation Model
- **Stage**: Pricing
- **Type**: Regression
- **Mục đích**: Tính toán phí bảo hiểm phù hợp dựa trên rủi ro
- **Input**: Risk assessment, coverage amount, policy type
- **Output**: Premium amount
- **Dependencies**: risk_assessment
- **Config**: `config/models/premium_calculation_config.yaml`

### 4. Claim Prediction Model
- **Stage**: Risk Management
- **Type**: Classification
- **Mục đích**: Dự đoán khả năng khách hàng sẽ claim trong tương lai
- **Input**: Policy details, customer behavior, historical claims
- **Output**: Claim probability
- **Dependencies**: risk_assessment
- **Config**: `config/models/claim_prediction_config.yaml`

### 5. Claim Validation Model
- **Stage**: Claims Processing
- **Type**: Classification
- **Mục đích**: Xác thực tính hợp lệ của claim
- **Input**: Claim details, policy information, supporting documents
- **Output**: Validation result (valid, suspicious, invalid)
- **Dependencies**: fraud_detection
- **Config**: `config/models/claim_validation_config.yaml`

### 6. Claim Amount Estimation Model
- **Stage**: Claims Processing
- **Type**: Regression
- **Mục đích**: Ước tính số tiền claim hợp lý
- **Input**: Claim type, damage assessment, policy coverage
- **Output**: Estimated claim amount
- **Dependencies**: claim_validation
- **Config**: `config/models/claim_amount_estimation_config.yaml`

### 7. Customer Segmentation Model
- **Stage**: Marketing
- **Type**: Clustering
- **Mục đích**: Phân khúc khách hàng theo đặc điểm và hành vi
- **Input**: Customer demographics, policy history, behavior data
- **Output**: Customer segment
- **Dependencies**: Không
- **Config**: `config/models/customer_segmentation_config.yaml`

### 8. Churn Prediction Model
- **Stage**: Retention
- **Type**: Classification
- **Mục đích**: Dự đoán khả năng khách hàng không gia hạn bảo hiểm
- **Input**: Policy history, claims history, customer interactions
- **Output**: Churn probability
- **Dependencies**: customer_segmentation
- **Config**: `config/models/churn_prediction_config.yaml`

### 9. Product Recommendation Model
- **Stage**: Sales
- **Type**: Classification
- **Mục đích**: Đề xuất sản phẩm bảo hiểm phù hợp cho khách hàng
- **Input**: Customer profile, current policies, needs assessment
- **Output**: Recommended products
- **Dependencies**: customer_segmentation
- **Config**: `config/models/product_recommendation_config.yaml`

### 10. Customer Lifetime Value Model
- **Stage**: Analytics
- **Type**: Regression
- **Mục đích**: Dự đoán giá trị khách hàng trọn đời cho công ty bảo hiểm
- **Input**: Customer segment, policy history, premium payments, claims
- **Output**: Customer lifetime value
- **Dependencies**: customer_segmentation, churn_prediction
- **Config**: `config/models/customer_lifetime_value_config.yaml`

## Workflow Dependencies

```
Risk Assessment ──┐
                  ├──> Premium Calculation
Fraud Detection   │
                  │
                  ├──> Claim Prediction
                  │
                  └──> Claim Validation ──> Claim Amount Estimation
                  
Customer Segmentation ──┬──> Churn Prediction ──┐
                         │                       │
                         └──> Product Recommendation
                                                      │
                                                      └──> Customer Lifetime Value
```

## Training Order

1. **Independent Models** (có thể train song song):
   - Risk Assessment
   - Fraud Detection
   - Customer Segmentation

2. **Dependent Models** (train sau):
   - Premium Calculation (sau Risk Assessment)
   - Claim Prediction (sau Risk Assessment)
   - Claim Validation (sau Fraud Detection)
   - Claim Amount Estimation (sau Claim Validation)
   - Churn Prediction (sau Customer Segmentation)
   - Product Recommendation (sau Customer Segmentation)
   - Customer Lifetime Value (sau Customer Segmentation, Churn Prediction)

## Model Types Summary

- **Classification** (6 models): Risk Assessment, Fraud Detection, Claim Prediction, Claim Validation, Churn Prediction, Product Recommendation
- **Regression** (3 models): Premium Calculation, Claim Amount Estimation, Customer Lifetime Value
- **Clustering** (1 model): Customer Segmentation

## Stage Distribution

- **Underwriting** (2 models): Risk Assessment, Fraud Detection
- **Pricing** (1 model): Premium Calculation
- **Risk Management** (1 model): Claim Prediction
- **Claims Processing** (2 models): Claim Validation, Claim Amount Estimation
- **Marketing** (1 model): Customer Segmentation
- **Retention** (1 model): Churn Prediction
- **Sales** (1 model): Product Recommendation
- **Analytics** (1 model): Customer Lifetime Value

## Workflows

### 1. Insurance Underwriting Workflow
- **Stages**: Underwriting → Pricing → Risk Management
- **Models**: Risk Assessment, Fraud Detection → Premium Calculation → Claim Prediction
- **Output**: Policy approval decision

### 2. Insurance Claims Processing Workflow
- **Stages**: Claims Processing
- **Models**: Claim Validation → Claim Amount Estimation
- **Output**: Claim decision và amount

### 3. Customer Management Workflow
- **Stages**: Marketing → Sales → Retention → Analytics
- **Models**: Customer Segmentation → Product Recommendation → Churn Prediction → Customer Lifetime Value
- **Output**: Customer insights và recommendations
