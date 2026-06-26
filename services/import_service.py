
###SU DUNG NHAP FILE EXCEL (CAN DOI TEN FILE THANH import_service.py)
# import pandas as pd
#
# def load_excel_files(
#     files,
#     progress_callback=None
# ):
#
#     all_data = []
#
#     for idx, excel_file in enumerate(files):
#
#         ##doc them cot date
#         df = pd.read_excel(
#             excel_file,
#             dtype=str,
#             usecols=[
#                 "File_Date",
#                 "Date",  # thêm
#                 "EQPID",
#                 "LOTID",
#                 "ZONE",
#                 "SLOT",
#                 "FULLSITE",
#                 "BIN",
#                 "SCRAP",
#                 "QTY",
#                 "BCODE"
#             ]
#         )
#
#         if "SCRAP" in df.columns:
#
#             def fix_scrap(value):
#
#                 if pd.isna(value):
#                     return ""
#
#                 value = str(value)
#
#                 if "day" not in value.lower():
#                     return value
#
#                 try:
#
#                     day_part, time_part = value.split(",")
#
#                     days = int(
#                         day_part.split()[0]
#                     )
#
#                     hours = int(
#                         time_part.strip().split(":")[0]
#                     )
#
#                     return str(
#                         days * 24 + hours
#                     )
#
#                 except Exception:
#
#                     return value
#
#             df["SCRAP"] = (
#                 df["SCRAP"]
#                 .apply(fix_scrap)
#             )
#             df["Time"] = (
#                 df["Date"]
#                 .fillna("")
#                 .astype(str)
#                 .str.extract(
#                     r"\d+-(\d{2}:\d{2}:\d{2})"
#                 )
#             )
#         df["Datetime"] = pd.to_datetime(
#             df["File_Date"].astype(str)
#             + " "
#             + df["Time"].astype(str),
#             format="%Y%m%d %H:%M:%S",
#             errors="coerce"
#         )
#         df["Datetime"] = (
#             df["Datetime"]
#             .dt.strftime("%Y-%m-%d %H:%M:%S")
#         )
#
#         df["Fail"] = (
#             df["BIN"]
#             .fillna("")
#             .astype(str)
#             .str.count("[2-9]")
#         )
#
#         df["Handler"] = (
#             df["EQPID"]
#             .fillna("")
#             .astype(str)
#             .str[-1]
#         )
#
#         df["EQP"] = (
#             df["EQPID"]
#             .fillna("")
#             .astype(str)
#             .str[:-1]
#         )
#
#         df["Model"] = (
#             df["BCODE"]
#             .fillna("")
#             .astype(str)
#             .str.slice(12, 17)
#         )
#
#         all_data.append(df)
#
#         if progress_callback:
#
#             percent = int(
#                 ((idx + 1) / len(files))
#                 * 100
#             )
#
#             progress_callback(percent)
#
#     result = pd.concat(
#         all_data,
#         ignore_index=True
#     )
#
#     print(
#         "TOTAL ROWS:",
#         len(result)
#         # print(result)
#     )
#
#     return result

###DOC TRUC TIEP FILE LOG TU FOLDER
import os
import pandas as pd


def get_txt_files_from_folders(folders):

    txt_files = []

    for folder in folders:

        for file_name in os.listdir(folder):

            if file_name.lower().endswith(".txt"):

                txt_files.append(
                    os.path.join(
                        folder,
                        file_name
                    )
                )

    return txt_files
def read_log_file(file_path):

    encodings = [
        "utf-8",
        "cp949",
        "iso-8859-1",
        "windows-1252"
    ]

    for encoding in encodings:

        try:

            with open(
                    file_path,
                    "r",
                    encoding=encoding
            ) as f:

                return f.readlines()

        except Exception:

            continue

    raise Exception(
        f"Cannot read file:\n{file_path}"
    )
def load_log_date(
        root_folder,
        selected_date,
        progress_callback=None
):


    txt_files = get_txt_files_by_date(
        root_folder,
        selected_date
    )

    rows = []

    total_files = len(txt_files)

    for index, file_path in enumerate(txt_files):

        file_date = (
            os.path.basename(file_path)
            [:10]
            .replace("-", "")
        )

        with open_log_file(file_path) as f:

            for line in f:

                if "FUNCTION=SLOT_END" not in line:
                    continue

                try:

                    parts = line.split()

                    eqpid = (
                        parts[6]
                        .split("=")[1]
                        .strip()
                    )

                    lotid = (
                        parts[3]
                        .split("=")[1]
                        .strip()
                    )

                    zone = (
                        parts[10]
                        .split("=")[1]
                        .strip()
                    )

                    slot = (
                        parts[7]
                        .split("=")[1]
                        .strip()
                    )

                    bin_value = (
                        parts[8]
                        .split("=")[1]
                        .strip()
                    )

                    scrap = (
                        parts[11]
                        .split("=")[1]
                        .strip()
                    )

                    bcode = (
                        parts[2]
                        .split("=")[1]
                        .strip()
                    )

                    date = parts[0][4:-1]

                    qty = sum(
                        c.isdigit()
                        for c in bin_value
                    )

                    fail = sum(
                        c in "23456789"
                        for c in bin_value
                    )

                    rows.append(
                        {
                            "LOTID": lotid,
                            "File_Date": file_date,
                            "Date": f"[{date}]",
                            "EQPID": eqpid,
                            "ZONE": zone,
                            "SLOT": slot,
                            "BCODE": bcode,
                            "BIN": bin_value,
                            "SCRAP": scrap,
                            "QTY": qty,
                            "Fail": fail
                        }
                    )

                except Exception:

                    continue

    df = pd.DataFrame(rows)

    # Datetime

    df["Time"] = (
        df["Date"]
        .astype(str)
        .str.extract(
            r"(\d{2}:\d{2}:\d{2})",
            expand=False
        )
    )

    df["Datetime"] = pd.to_datetime(
        df["File_Date"]
        + " "
        + df["Time"],
        format="%Y%m%d %H:%M:%S",
        errors="coerce"
    )

    df["Datetime"] = (
        df["Datetime"]
        .dt.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )

    # Handler

    df["Handler"] = (
        df["EQPID"]
        .astype(str)
        .str[-1]
    )

    # EQP

    df["EQP"] = (
        df["EQPID"]
        .astype(str)
        .str[:-1]
    )

    # Model

    df["Model"] = (
        df["BCODE"]
        .astype(str)
        .str.slice(
            12,
            17
        )
    )

    print(
        "TOTAL ROWS:",
        len(df),
        "TOTAL FILE",total_files
    )

    return df
def open_log_file(file_path):

    encodings = [
        "utf-8",
        "cp949",
        "iso-8859-1",
        "windows-1252"
    ]

    for encoding in encodings:

        try:

            return open(
                file_path,
                "r",
                encoding=encoding
            )

        except Exception:

            continue

    raise Exception(
        f"Cannot read file:\n{file_path}"
    )
def get_txt_files_by_date(
        root_folder,
        selected_date
):

    txt_files = []

    for root, dirs, files in os.walk(
            root_folder
    ):

        for file_name in files:

            if not file_name.lower().endswith(
                    ".txt"
            ):
                continue

            if not file_name.startswith(
                    selected_date
            ):
                continue

            txt_files.append(
                os.path.join(
                    root,
                    file_name
                )
            )

    return txt_files