# 🚀 Quick Start Guide

## Installation (Choose One Method)

### Method 1: Automated Setup (Recommended)

```bash
cd neo_retail_scout
./setup.sh
```

### Method 2: Manual Setup

```bash
cd neo_retail_scout

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add: GOOGLE_API_KEY=your_key_here

# Generate test data
python3 scripts/generate_mock_data.py
```

## Running the Application

```bash
streamlit run app.py
```

The app will open at: http://localhost:8501

## Quick Test

1. **Upload PDF**: Use the generated `data/NeoStats_Spring_Catalog.pdf`
2. **Select Mode**: Choose "Concise" or "Detailed"
3. **Ask Questions**:
   - "What is the price of Sony WH-1000XM5 Headphones?"
   - "Is our Sony headphone price competitive?"
   - "Compare our Logitech mouse pricing with the market"

## Expected Results

### Concise Mode Example

**Q**: "Is our Sony WH-1000XM5 Headphones price competitive?"

**A**: "Our Sony WH-1000XM5 Headphones are priced at $450.00, which is significantly higher than the current market average of approximately $348. We recommend reducing the price by at least $100 to remain competitive."

### Detailed Mode Example

**Q**: "Is our Sony WH-1000XM5 Headphones price competitive?"

**A**:

```markdown
### Price Comparison

| Source         | Price   | Details                               |
| -------------- | ------- | ------------------------------------- |
| Our Catalog    | $450.00 | Sony WH-1000XM5 Headphones - In Stock |
| Market Average | $348.00 | Based on current retailer pricing     |

### Analysis

- **Price Gap**: $102.00 (29% higher than market)
- **Competitive Position**: Overpriced
- **Market Context**: Major retailers selling at $348-$398

### Strategic Recommendation

1. **Immediate Price Reduction**: Lower to $349-$369 range
2. **Market Positioning**: Risk of losing customers to competitors
3. **Risk Assessment**: High - significant price disadvantage
```

## Troubleshooting

| Issue                         | Solution                                                      |
| ----------------------------- | ------------------------------------------------------------- |
| "GOOGLE_API_KEY not found"    | Edit `.env` and add your API key                              |
| "No module named 'streamlit'" | Run `pip install -r requirements.txt`                         |
| "No content found in PDF"     | Regenerate test data: `python3 scripts/generate_mock_data.py` |

## File Locations

- **Test Catalog**: `data/NeoStats_Spring_Catalog.pdf`
- **Configuration**: `.env` (create from `.env.example`)
- **Main App**: `app.py`

---

**Need Help?** Check the full [README.md](README.md) for detailed documentation.
