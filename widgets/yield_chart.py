
##fix chiều rộng cột
# from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
# from matplotlib.figure import Figure
# from matplotlib.ticker import FuncFormatter
# import numpy as np   # 🟢 THÊM DÒNG NÀY
# from matplotlib.ticker import MultipleLocator
# class YieldChart(FigureCanvasQTAgg):
#
#     def __init__(self):
#
#         self.fig = Figure(
#             figsize=(10, 4),
#         )
#
#         super().__init__(self.fig)
#
#     def plot_data(self, data):
#
#         self.fig.clear()
#
#         ax1 = self.fig.add_subplot(111)
#         ax2 = ax1.twinx()
#
#         eqps = []
#         qtys = []
#         ppms = []
#         yields = []
#
#         for row in data:
#
#             if row[0] == "Total":
#                 continue
#
#             eqps.append(row[0])
#             qtys.append(float(row[1]))
#             ppms.append(float(row[4]))
#
#             yield_value = str(row[5]).replace("%", "")
#             yields.append(float(yield_value))
#
#         # ==================================================
#         # 🟢 FIX 1: TẠO TRỤC X NUMERIC
#         # ==================================================
#         x = np.arange(len(eqps))   # 🟢 THÊM
#
#         # ==================================================
#         # AREA (IN)
#         # 🔴 THAY eqps -> x
#         # ==================================================
#         ax1.fill_between(
#             x,        # 🔴 THAY eqps -> x
#             qtys,
#             alpha=0.25,
#             label="In"
#         )
#
#         ax1.grid(
#             axis="y",
#             linestyle="--",
#             alpha=0.3
#         )
#
#         # ==================================================
#         # BAR (PPM)
#         # 🔴 THAY eqps -> x
#         # ==================================================
#         bars = ax1.bar(
#             x,        # 🔴 THAY eqps -> x
#             ppms,
#             width=0.35,
#             label="Fail PPM"
#         )
#
#         for bar in bars:
#
#             value = bar.get_height()
#
#             ax1.text(
#                 bar.get_x() + bar.get_width() / 2,
#                 value,
#                 f"{value:.1f}",
#                 ha="center",
#                 va="bottom",
#                 fontsize=8
#             )
#
#         # ==================================================
#         # YIELD LINE
#         # 🔴 THAY eqps -> x
#         # ==================================================
#         ax2.plot(
#             x,        # 🔴 THAY eqps -> x
#             yields,
#             marker="o",
#             linewidth=2,
#             label="Yield"
#         )
#
#         # ==================================================
#         # LABEL YIELD
#         # 🔴 THAY eqps -> x
#         # ==================================================
#         for xi, y in zip(x, yields):
#
#             ax2.text(
#                 xi,
#                 y + 0.2,
#                 f"{y:.2f}%",
#                 ha="center",
#                 fontsize=9
#             )
#
#         # ==================================================
#         # 🟢 FIX 2: SET X LABEL + TICKS
#         # ==================================================
#         ax1.set_xticks(x)
#         ax1.set_xticklabels(eqps)
#
#         # ==================================================
#         # 🟢 FIX 3: KHÓA CHIỀU NGANG (QUAN TRỌNG NHẤT)
#         # ==================================================
#         min_slots = 10
#
#         ax1.set_xlim(
#             -0.5,
#             max(len(x) - 0.5, min_slots)
#         )
#
#         # ==================================================
#         # LEFT Y
#         # ==================================================
#         # max_ppm = max(ppms) if ppms else 0
#         #
#         # ax1.set_ylim(0, max_ppm * 1.1 if max_ppm > 0 else 1)
#         max_ppm = max(ppms) if ppms else 0
#
#         upper = max(100000, max_ppm * 1.1)
#
#         ax1.set_ylim(0, upper)
#
#         ax1.set_ylabel("PPM")
#         ax1.yaxis.set_major_locator(
#             MultipleLocator(10000)
#         )
#         # ==================================================
#         # RIGHT Y (YIELD)
#         # ==================================================
#         ax2.set_ylim(90, 100)
#
#         ax2.yaxis.set_major_formatter(
#             FuncFormatter(lambda x, pos: f"{x:.0f}%")
#         )
#
#         ax2.set_ylabel("Yield")
#
#         # ==================================================
#         # REMOVE BORDER
#         # ==================================================
#         for spine in ax1.spines.values():
#             spine.set_visible(False)
#
#         for spine in ax2.spines.values():
#             spine.set_visible(False)
#
#         # ==================================================
#         # REMOVE TICKS
#         # ==================================================
#         ax1.tick_params(axis="both", length=0)
#         ax2.tick_params(axis="both", length=0)
#
#         # ==================================================
#         # LEGEND
#         # ==================================================
#         lines1, labels1 = ax1.get_legend_handles_labels()
#         lines2, labels2 = ax2.get_legend_handles_labels()
#
#         ax1.legend(
#             lines1 + lines2,
#             labels1 + labels2,
#             loc="upper center",
#             bbox_to_anchor=(0.5, 1.15),
#             ncol=3,
#             frameon=False
#         )
#         self.fig.tight_layout(
#             rect=[0, 0.03, 1, 0.92]
#         )
#
#         self.draw()
#
#     def clear_chart(self):
#
#         self.fig.clear()
#         self.draw()

###TOI UU LAI CAU TRUC
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter, MultipleLocator
import numpy as np


class YieldChart(FigureCanvasQTAgg):

    def __init__(self):

        self.fig = Figure(
            figsize=(10, 4),
        )

        super().__init__(self.fig)

        self.ax1 = self.fig.add_subplot(111)
        self.ax2 = self.ax1.twinx()

    def plot_data(self, data):

        self.ax1.clear()
        self.ax2.clear()

        if not data:
            self.draw_idle()
            return

        ax1 = self.ax1
        ax2 = self.ax2

        eqps = []
        qtys = []
        ppms = []
        yields = []

        for row in data:

            if row[0] == "Total":
                continue

            eqps.append(row[0])
            qtys.append(float(row[1]))
            ppms.append(float(row[4]))

            yield_value = str(row[5]).replace("%", "")
            yields.append(float(yield_value))

        # ==========================================
        # X
        # ==========================================

        x = np.arange(len(eqps))

        # ==========================================
        # IN AREA
        # ==========================================

        ax1.fill_between(
            x,
            qtys,
            alpha=0.25,
            label="In"
        )

        ax1.grid(
            axis="y",
            linestyle="--",
            alpha=0.3
        )

        # ==========================================
        # FAIL PPM BAR
        # ==========================================

        bars = ax1.bar(
            x,
            ppms,
            width=0.35,
            label="Fail PPM"
        )

        for bar in bars:

            value = bar.get_height()

            ax1.text(
                bar.get_x() + bar.get_width() / 2,
                value,
                f"{value:.1f}",
                ha="center",
                va="bottom",
                fontsize=8
            )

        # ==========================================
        # YIELD LINE
        # ==========================================

        ax2.plot(
            x,
            yields,
            marker="o",
            linewidth=2,
            label="Yield"
        )

        for xi, y in zip(x, yields):

            ax2.text(
                xi,
                y + 0.2,
                f"{y:.2f}%",
                ha="center",
                fontsize=9
            )

        # ==========================================
        # X AXIS
        # ==========================================

        ax1.set_xticks(x)
        ax1.set_xticklabels(eqps)

        min_slots = 10

        ax1.set_xlim(
            -0.5,
            max(len(x) - 0.5, min_slots)
        )

        # ==========================================
        # LEFT Y
        # ==========================================

        max_ppm = max(ppms) if ppms else 0

        upper = max(
            100000,
            max_ppm * 1.1
        )

        ax1.set_ylim(
            0,
            upper
        )

        ax1.set_ylabel("PPM")

        ax1.yaxis.set_major_locator(
            MultipleLocator(10000)
        )

        # ==========================================
        # RIGHT Y
        # ==========================================

        ax2.set_ylim(
            90,
            100
        )

        ax2.yaxis.set_major_formatter(
            FuncFormatter(
                lambda x, pos: f"{x:.0f}%"
            )
        )

        ax2.set_ylabel("Yield")

        # ==========================================
        # REMOVE BORDER
        # ==========================================

        for ax in (ax1, ax2):

            for spine in ax.spines.values():
                spine.set_visible(False)

        # ==========================================
        # REMOVE TICKS
        # ==========================================

        for ax in (ax1, ax2):

            ax.tick_params(
                axis="both",
                which="both",
                length=0
            )

        # ==========================================
        # LEGEND
        # ==========================================

        lines1, labels1 = ax1.get_legend_handles_labels()
        lines2, labels2 = ax2.get_legend_handles_labels()

        ax1.legend(
            lines1 + lines2,
            labels1 + labels2,
            loc="upper center",
            bbox_to_anchor=(0.5, 1.15),
            ncol=3,
            frameon=False
        )

        self.fig.tight_layout(
            rect=[0, 0.03, 1, 0.92]
        )

        self.draw_idle()

    def clear_chart(self):

        self.ax1.clear()
        self.ax2.clear()

        self.draw_idle()