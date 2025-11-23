# Kế hoạch 10 ML Models cho Quy trình Bảo hiểm Số End-to-End

## Tổng quan

Quy trình bảo hiểm số end-to-end bao gồm các giai đoạn từ onboarding khách hàng, đánh giá rủi ro, tính phí, quản lý claims, đến retention và analytics.

## 10 ML Models được xác định

### 1. Risk Assessment Model (Đánh giá rủi ro)
- **Stage**: Underwriting
- **Type**: Classification
- **Mục đích**: Đánh giá mức độ rủi ro của khách hàng khi mua bảo hiểm
- **Input**: Thông tin khách hàng, lịch sử bảo hiểm, health records
- **Output**: Risk level (low, medium, high, very high)
- **Dependencies**: Không

### 2. Fraud Detection Model (Phát hiện gian lận)
- **Stage**: Underwriting
- **Type**: Classification
- **Mục đích**: Phát hiện gian lận trong đơn đăng ký bảo hiểm
- **Input**: Application data, device info, historical patterns
- **Output**: Fraud probability
- **Dependencies**: Không

### 3. Premium Calculation Model (Tính toán phí bảo hiểm)
- **Stage**: Pricing
- **Type**: Regression
- **Mục đích**: Tính toán phí bảo hiểm phù hợp dựa trên rủi ro
- **Input**: Risk assessment, coverage amount, policy type
- **Output**: Premium amount
- **Dependencies**: risk_assessment

### 4. Claim Prediction Model (Dự đoán khả năng claim)
- **Stage**: Risk Management
- **Type**: Classification
- **Mục đích**: Dự đoán khả năng khách hàng sẽ claim trong tương lai
- **Input**: Policy details, customer behavior, historical claims
- **Output**: Claim probability
- **Dependencies**: risk_assessment

### 5. Claim Validation Model (Xác thực claim)
- **Stage**: Claims Processing
- **Type**: Classification
- **Mục đích**: Xác thực tính hợp lệ của claim
- **Input**: Claim details, policy information, supporting documents
- **Output**: Validation result (valid, suspicious, invalid)
- **Dependencies**: fraud_detection

### 6. Claim Amount Estimation Model (Ước tính số tiền claim)
- **Stage**: Claims Processing
- **Type**: Regression
- **Mục đích**: Ước tính số tiền claim hợp lý
- **Input**: Claim type, damage assessment, policy coverage
- **Output**: Estimated claim amount
- **Dependencies**: claim_validation

### 7. Customer Segmentation Model (Phân khúc khách hàng)
- **Stage**: Marketing
- **Type**: Clustering
- **Mục đích**: Phân khúc khách hàng theo đặc điểm và hành vi
- **Input**: Customer demographics, policy history, behavior data
- **Output**: Customer segment
- **Dependencies**: Không

### 8. Churn Prediction Model (Dự đoán khách hàng rời bỏ)
- **Stage**: Retention
- **Type**: Classification
- **Mục đích**: Dự đoán khả năng khách hàng không gia hạn bảo hiểm
- **Input**: Policy history, claims history, customer interactions
- **Output**: Churn probability
- **Dependencies**: customer_segmentation

### 9. Product Recommendation Model (Đề xuất sản phẩm)
- **Stage**: Sales
- **Type**: Classification
- **Mục đích**: Đề xuất sản phẩm bảo hiểm phù hợp cho khách hàng
- **Input**: Customer profile, current policies, needs assessment
- **Output**: Recommended products
- **Dependencies**: customer_segmentation

### 10. Customer Lifetime Value Model (Giá trị khách hàng trọn đời)
- **Stage**: Analytics
- **Type**: Regression
- **Mục đích**: Dự đoán giá trị khách hàng trọn đời cho công ty bảo hiểm
- **Input**: Customer segment, policy history, premium payments, claims
- **Output**: Customer lifetime value
- **Dependencies**: customer_segmentation, churn_prediction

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

## Stages Distribution

- **Underwriting** (2 models): Risk Assessment, Fraud Detection
- **Pricing** (1 model): Premium Calculation
- **Risk Management** (1 model): Claim Prediction
- **Claims Processing** (2 models): Claim Validation, Claim Amount Estimation
- **Marketing** (1 model): Customer Segmentation
- **Retention** (1 model): Churn Prediction
- **Sales** (1 model): Product Recommendation
- **Analytics** (1 model): Customer Lifetime Value

## Implementation Plan

1. Update model_catalog.yaml với 10 models mới
2. Tạo config files cho từng model
3. Update cấu trúc thư mục data/ và models/
4. Update workflows
5. Update documentation
6. Update examples và references


