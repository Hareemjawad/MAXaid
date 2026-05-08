# MAXaid

MAXaid is a production-style Streamlit application designed for healthcare assistance, featuring AI services, recommendation engines, and financial planning modules.

## Project Structure

- `app.py`: Main entry point for the Streamlit application.
- `assets/`: Custom styles and static assets.
- `components/`: Reusable Streamlit UI components.
- `data/`: CSV data files for hospitals, treatments, and financing.
- `database/`: SQL schema and database files.
- `pages/`: Multi-page application structure.
- `services/`: Backend logic and AI service integrations.
- `utils/`: Helper functions, validators, and constants.

## Setup

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure your environment variables in `.env`.
4. Run the application:
   ```bash
   streamlit run app.py
   ```
