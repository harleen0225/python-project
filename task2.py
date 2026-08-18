import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)

from io import BytesIO
from datetime import datetime


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Automated PDF Report Generator",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Automated Report Generation")
st.write(
    "Upload a CSV file to analyze the data and automatically "
    "generate a formatted PDF report."
)


# ============================================================
# FILE UPLOAD
# ============================================================

uploaded_file = st.file_uploader(
    "Upload CSV file",
    type=["csv"]
)


# ============================================================
# PDF GENERATION FUNCTION
# ============================================================

def generate_pdf(df):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Title"],
        fontSize=22,
        alignment=TA_CENTER,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "HeadingStyle",
        parent=styles["Heading2"],
        fontSize=15,
        spaceBefore=15,
        spaceAfter=10
    )

    normal_style = styles["BodyText"]

    elements = []

    # --------------------------------------------------------
    # TITLE
    # --------------------------------------------------------

    elements.append(
        Paragraph(
            "Automated Data Analysis Report",
            title_style
        )
    )

    elements.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
            normal_style
        )
    )

    elements.append(Spacer(1, 20))

    # --------------------------------------------------------
    # DATASET SUMMARY
    # --------------------------------------------------------

    elements.append(
        Paragraph(
            "1. Dataset Summary",
            heading_style
        )
    )

    summary_data = [
        ["Parameter", "Value"],
        ["Number of Rows", str(df.shape[0])],
        ["Number of Columns", str(df.shape[1])],
        ["Missing Values", str(df.isnull().sum().sum())],
        ["Duplicate Rows", str(df.duplicated().sum())]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[3 * inch, 2.5 * inch]
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.grey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 7)
        ])
    )

    elements.append(summary_table)

    elements.append(Spacer(1, 20))

    # --------------------------------------------------------
    # COLUMN INFORMATION
    # --------------------------------------------------------

    elements.append(
        Paragraph(
            "2. Column Information",
            heading_style
        )
    )

    column_data = [
        ["Column", "Data Type", "Missing Values"]
    ]

    for column in df.columns:

        column_data.append([
            str(column),
            str(df[column].dtype),
            str(df[column].isnull().sum())
        ])

    column_table = Table(
        column_data,
        repeatRows=1
    )

    column_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 5)
        ])
    )

    elements.append(column_table)

    elements.append(Spacer(1, 20))

    # --------------------------------------------------------
    # NUMERICAL ANALYSIS
    # --------------------------------------------------------

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    if len(numeric_columns) > 0:

        elements.append(
            Paragraph(
                "3. Numerical Data Analysis",
                heading_style
            )
        )

        stats = df[numeric_columns].describe().round(2)

        stats_data = [
            ["Statistic"] +
            [str(col) for col in numeric_columns]
        ]

        for index in stats.index:

            row = [str(index)]

            for column in numeric_columns:
                row.append(str(stats.loc[index, column]))

            stats_data.append(row)

        stats_table = Table(
            stats_data,
            repeatRows=1
        )

        stats_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("PADDING", (0, 0), (-1, -1), 5)
            ])
        )

        elements.append(stats_table)

        elements.append(PageBreak())

        # ----------------------------------------------------
        # GRAPHS
        # ----------------------------------------------------

        elements.append(
            Paragraph(
                "4. Data Visualization",
                heading_style
            )
        )

        for column in numeric_columns:

            plt.figure(figsize=(7, 4))

            plt.hist(
                df[column].dropna(),
                bins=10
            )

            plt.xlabel(column)
            plt.ylabel("Frequency")
            plt.title(f"Distribution of {column}")

            plt.tight_layout()

            image_buffer = BytesIO()

            plt.savefig(
                image_buffer,
                format="png",
                dpi=150
            )

            plt.close()

            image_buffer.seek(0)

            elements.append(
                Image(
                    image_buffer,
                    width=6 * inch,
                    height=3.4 * inch
                )
            )

            elements.append(Spacer(1, 15))

    # --------------------------------------------------------
    # DATA PREVIEW
    # --------------------------------------------------------

    elements.append(PageBreak())

    elements.append(
        Paragraph(
            "5. Data Preview",
            heading_style
        )
    )

    preview = df.head(10)

    preview_data = [
        [str(column) for column in preview.columns]
    ]

    for _, row in preview.iterrows():

        preview_data.append([
            str(value)
            for value in row
        ])

    preview_table = Table(
        preview_data,
        repeatRows=1
    )

    preview_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 7),
            ("PADDING", (0, 0), (-1, -1), 4)
        ])
    )

    elements.append(preview_table)

    # --------------------------------------------------------
    # FINAL REPORT
    # --------------------------------------------------------

    elements.append(Spacer(1, 30))

    elements.append(
        Paragraph(
            "Report generated automatically using Python, "
            "Pandas and ReportLab.",
            normal_style
        )
    )

    document.build(elements)

    buffer.seek(0)

    return buffer


# ============================================================
# MAIN APPLICATION
# ============================================================

if uploaded_file is not None:

    try:

        # Read CSV
        df = pd.read_csv(uploaded_file)

        # Remove unnecessary spaces
        df.columns = df.columns.str.strip()

        st.success("File uploaded successfully! ✅")

        # ----------------------------------------------------
        # DATA PREVIEW
        # ----------------------------------------------------

        st.subheader("📊 Uploaded Data")

        st.dataframe(
            df,
            use_container_width=True
        )

        # ----------------------------------------------------
        # BASIC INFORMATION
        # ----------------------------------------------------

        st.subheader("📈 Dataset Analysis")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Rows",
            df.shape[0]
        )

        col2.metric(
            "Columns",
            df.shape[1]
        )

        col3.metric(
            "Missing Values",
            int(df.isnull().sum().sum())
        )

        col4.metric(
            "Duplicate Rows",
            int(df.duplicated().sum())
        )

        # ----------------------------------------------------
        # NUMERICAL STATISTICS
        # ----------------------------------------------------

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns

        if len(numeric_columns) > 0:

            st.subheader("🔢 Statistical Analysis")

            st.dataframe(
                df[numeric_columns].describe(),
                use_container_width=True
            )

        # ----------------------------------------------------
        # GENERATE PDF
        # ----------------------------------------------------

        st.subheader("📄 Generate Report")

        if st.button("Generate PDF Report"):

            with st.spinner("Generating PDF report..."):

                pdf_file = generate_pdf(df)

            st.success(
                "PDF report generated successfully! ✅"
            )

            st.download_button(
                label="⬇️ Download PDF Report",
                data=pdf_file,
                file_name="automated_data_report.pdf",
                mime="application/pdf"
            )

    except Exception as e:

        st.error(
            f"Error while processing the file: {e}"
        )

else:

    st.info(
        "👆 Upload a CSV file to start generating your report."
    )