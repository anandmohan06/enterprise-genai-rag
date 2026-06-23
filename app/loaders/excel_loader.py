import pandas as pd
import logging

logger = logging.getLogger(__name__)

def load_excel(file_path):

    try:
        excel_data = pd.ExcelFile(file_path)

        all_text = []

        for sheet_name in excel_data.sheet_names:

            df = excel_data.parse(sheet_name)

            all_text.append(
                f"Sheet Name: {sheet_name}"
            )

            for _, row in df.iterrows():

                row_text = " | ".join(
                    f"{col}: {row[col]}"
                    for col in df.columns
                )

                all_text.append(row_text)

            all_text.append("\n")

        return "\n".join(all_text)

    except Exception as e:
        logger.exception(
            f"Error loading Excel file: {e}"
        )
        raise