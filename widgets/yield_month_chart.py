# import numpy as np
#
# from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
# from matplotlib.figure import Figure
# from matplotlib.ticker import MultipleLocator
# from datetime import datetime
# from matplotlib.ticker import FuncFormatter
# class YieldMonthChart(FigureCanvasQTAgg):
#
#     def __init__(self):
#
#         self.fig = Figure(
#             figsize=(12, 5)
#         )
#
#         super().__init__(self.fig)
#
#     def plot_data(
#             self,
#             data,
#             selected_codes,
#             all_scrap_codes
#     ):
#         if not data:
#             self.fig.clear()
#             self.draw()
#             return
#         # print("Selected codes =", selected_codes)
#         # print("All codes count =", len(all_scrap_codes))
#
#         self.fig.clear()
#
#         ax_ppm = self.fig.add_subplot(111)
#
#         # ==========================
#         # DATE
#         # ==========================
#
#         dates = []
#
#         in_qty = []
#
#         cum_yield = []
#
#         for row in data:
#             date_text = str(row[0])
#
#             display_date = datetime.strptime(
#                 date_text,
#                 "%Y%m%d"
#             ).strftime(
#                 "%d/%m"
#             )
#
#             dates.append(
#                 display_date
#             )
#
#             in_qty.append(
#                 int(row[1] or 0)
#             )
#
#             yield_text = str(row[4]).replace("%", "")
#
#             cum_yield.append(
#                 float(yield_text)
#             )
#
#         x = np.arange(len(dates))
#
#         # ==========================
#         # IN AREA
#         # ==========================
#
#         ax_in = ax_ppm
#         ax_ppm.fill_between(
#             x,
#             in_qty,
#             alpha=0.15,
#             label="In"
#         )
#
#
#         ax_in.grid(
#             which="minor",
#             axis="y",
#             color="#F2F2F2",
#             linewidth=0.5
#         )
#
#         ax_in.set_yticks([])
#
#         ax_in.spines["right"].set_visible(
#             False
#         )
#
#         # ==========================
#         # ERROR STACK BAR
#         # ==========================
#
#         code_to_col = {
#             code: idx + 5
#             for idx, code in enumerate(all_scrap_codes)
#         }
#
#         bottom = np.zeros(
#             len(dates)
#         )
#
#         bar_handles = []
#
#         for code in selected_codes:
#
#
#             if code not in code_to_col:
#                 # print("Not found:", code)
#                 continue
#
#             col_index = code_to_col[code]
#
#             values = []
#
#             for row in data:
#
#                 value = row[col_index]
#
#                 if value == "":
#                     value = 0
#
#                 values.append(
#                     float(value)
#                 )
#
#             bars = ax_ppm.bar(
#                 x,
#                 values,
#                 bottom=bottom,
#                 width=0.6,
#                 label=code
#             )
#
#             bar_handles.append(
#                 bars
#             )
#
#             bottom += np.array(
#                 values
#             )
#
#         # ==========================
#         # CUM YIELD
#         # ==========================
#
#         ax_yield = ax_ppm.twinx()
#
#         line = ax_yield.plot(
#             x,
#             cum_yield,
#             marker="o",
#             linewidth=2,
#             label="Cum Yield (%)"
#         )
#
#         # ==========================
#         # LABEL
#         # ==========================
#         for xi, y in zip(
#                 x,
#                 cum_yield
#         ):
#             ax_yield.text(
#                 xi,
#                 y + 0.03,
#                 f"{y:.2f}%",
#                 ha="center",
#                 fontsize=8
#             )
#
#         # ==========================
#         # AXIS
#         # ==========================
#
#         ax_ppm.set_ylabel(
#             "PPM"
#         )
#
#         ax_yield.set_ylabel(
#             "Cum Yield (%)"
#         )
#
#         ax_ppm.set_xlabel(
#             "Day"
#         )
#
#         ax_ppm.grid(
#             axis="y",
#             alpha=0.3
#         )
#
#         # ==========================
#         # YIELD RANGE
#         # ==========================
#
#         ymin = min(cum_yield)
#
#         ymax = max(cum_yield)
#
#
#         margin = (
#             ymax - ymin
#         ) * 0.2
#
#         if margin == 0:
#             margin = 0.5
#
#         ax_yield.set_ylim(
#             ymin - margin,
#             ymax + margin
#         )
#         ax_yield.yaxis.set_major_formatter(
#             FuncFormatter(
#                 lambda x, pos: f"{x:.0f}%"
#             )
#         )
#         ax_yield.set_ylim(90, 100)
#         ax_yield.yaxis.set_major_locator(MultipleLocator(2))
#
#         # ==========================
#         # LEGEND
#         # ==========================
#
#         h1, l1 = ax_ppm.get_legend_handles_labels()
#
#         h2, l2 = ax_yield.get_legend_handles_labels()
#
#
#         ax_ppm.set_ylim(0, 20000)  # 🔥 FIX CỨNG LUÔN 20000
#
#         ax_ppm.yaxis.set_major_locator(
#             MultipleLocator(2000)
#         )
#
#         ax_ppm.legend(
#              h1 + h2,
#              l1 + l2,
#             loc="upper center",
#             bbox_to_anchor=(0.5, 1.15),
#             ncol=8,
#             frameon=False
#         )
#
#
#         # ==========================
#         # TITLE
#         # ==========================
#
#         ax_ppm.set_title(
#             ""
#         )
#         # Bỏ viền
#         for ax in [ax_ppm, ax_yield, ax_in]:
#             for spine in ax.spines.values():
#                 spine.set_visible(False)
#
#         # Bỏ tick
#         for ax in [ax_ppm, ax_yield, ax_in]:
#             ax.tick_params(axis="both", which="both", length=0)
#
#         # Chỉ giữ grid ngang mờ
#         ax_ppm.set_axisbelow(True)
#
#         ax_ppm.grid(
#             axis="y",
#             which="major",
#             linestyle="--",
#             linewidth=0.8,
#             # alpha=0.3,
#             color="#D9D9D9"
#         )
#
#         ax_yield.grid(False)
#         ax_ppm.set_xticks(x)
#
#         ax_ppm.set_xticklabels(
#             dates,
#             rotation=0
#         )
#         min_slots = 31
#
#         ax_ppm.set_xlim(
#             -0.5,
#             max(len(x) - 0.5, min_slots)
#         )
#
#         self.fig.tight_layout()
#
#         self.draw()

###TOI UU THAY DOI CAU TRUC
import numpy as np

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.ticker import MultipleLocator, FuncFormatter
from datetime import datetime


class YieldMonthChart(FigureCanvasQTAgg):

    def __init__(self):

        self.fig = Figure(figsize=(12, 5))

        super().__init__(self.fig)

        self.ax_ppm = self.fig.add_subplot(111)
        self.ax_yield = self.ax_ppm.twinx()

        self.fig.subplots_adjust(
            left=0.07,
            right=0.93,
            top=0.88,
            bottom=0.12
        )

    def plot_data(
            self,
            data,
            selected_codes,
            all_scrap_codes
    ):

        self.ax_ppm.clear()
        self.ax_yield.clear()

        ax_ppm = self.ax_ppm
        ax_yield = self.ax_yield

        if not data:
            self.draw_idle()
            return

        # ==========================
        # PREPARE DATA
        # ==========================

        dates = [
            datetime.strptime(
                str(row[0]),
                "%Y%m%d"
            ).strftime("%d/%m")
            for row in data
        ]

        in_qty = [
            int(row[1] or 0)
            for row in data
        ]

        cum_yield = [
            float(str(row[4]).replace("%", ""))
            for row in data
        ]

        x = np.arange(len(dates))

        # ==========================
        # IN AREA
        # ==========================

        ax_ppm.fill_between(
            x,
            in_qty,
            alpha=0.15,
            label="In"
        )

        ax_ppm.grid(
            which="minor",
            axis="y",
            color="#F2F2F2",
            linewidth=0.5
        )

        ax_ppm.set_yticks([])

        ax_ppm.spines["right"].set_visible(False)

        # ==========================
        # STACK BAR
        # ==========================

        code_to_col = {
            code: idx + 5
            for idx, code in enumerate(all_scrap_codes)
        }

        bottom = np.zeros(
            len(data),
            dtype=float
        )

        for code in selected_codes:

            col_index = code_to_col.get(code)

            if col_index is None:
                continue

            values = np.asarray(
                [
                    float(row[col_index] or 0)
                    for row in data
                ],
                dtype=float
            )

            ax_ppm.bar(
                x,
                values,
                bottom=bottom,
                width=0.6,
                label=code
            )

            bottom += values

        # ==========================
        # YIELD
        # ==========================

        ax_yield.plot(
            x,
            cum_yield,
            marker="o",
            linewidth=2,
            label="Cum Yield (%)"
        )

        for xi, y in zip(x, cum_yield):

            ax_yield.text(
                xi,
                y + 0.03,
                f"{y:.2f}%",
                ha="center",
                fontsize=8
            )

        # ==========================
        # AXIS
        # ==========================

        ax_ppm.set_ylabel("PPM")
        ax_ppm.set_xlabel("Day")

        ax_yield.set_ylabel("Cum Yield (%)")

        ymin = min(cum_yield)
        ymax = max(cum_yield)

        margin = (ymax - ymin) * 0.2

        if margin == 0:
            margin = 0.5

        ax_yield.set_ylim(
            ymin - margin,
            ymax + margin
        )

        ax_yield.yaxis.set_major_formatter(
            FuncFormatter(
                lambda x, pos: f"{x:.0f}%"
            )
        )

        ax_yield.set_ylim(90, 100)

        ax_yield.yaxis.set_major_locator(
            MultipleLocator(2)
        )

        ax_ppm.set_ylim(0, 20000)

        ax_ppm.yaxis.set_major_locator(
            MultipleLocator(2000)
        )

        # ==========================
        # LEGEND
        # ==========================

        h1, l1 = ax_ppm.get_legend_handles_labels()

        h2, l2 = ax_yield.get_legend_handles_labels()

        ax_ppm.legend(
            h1 + h2,
            l1 + l2,
            loc="upper center",
            bbox_to_anchor=(0.5, 1.15),
            ncol=8,
            frameon=False
        )

        # ==========================
        # STYLE
        # ==========================

        ax_ppm.set_title("")

        for ax in (ax_ppm, ax_yield):

            for spine in ax.spines.values():
                spine.set_visible(False)

            ax.tick_params(
                axis="both",
                which="both",
                length=0
            )

        ax_ppm.set_axisbelow(True)

        ax_ppm.grid(
            axis="y",
            which="major",
            linestyle="--",
            linewidth=0.8,
            color="#D9D9D9"
        )

        ax_yield.grid(False)

        ax_ppm.set_xticks(x)

        ax_ppm.set_xticklabels(
            dates,
            rotation=0
        )

        min_slots = 31

        ax_ppm.set_xlim(
            -0.5,
            max(len(x) - 0.5, min_slots)
        )

        self.draw_idle()