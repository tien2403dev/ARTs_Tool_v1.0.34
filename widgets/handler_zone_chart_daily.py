# from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
# from matplotlib.figure import Figure
# from matplotlib.ticker import MultipleLocator, FuncFormatter
#
#
# class HandlerZoneChartDaily(FigureCanvasQTAgg):
#
#     def __init__(self):
#
#         self.fig = Figure(
#             figsize=(5, 3),
#             dpi=100
#         )
#
#         super().__init__(self.fig)
#
#         self.ax1 = self.fig.add_subplot(111)
#         self.ax2 = self.ax1.twinx()
#
#         self.fig.subplots_adjust(
#             left=0.08,
#             right=0.92,
#             top=0.75,
#             bottom=0.18
#         )
#
#     def clear_chart(self):
#
#         self.ax1.clear()
#         self.ax2.clear()
#         self.draw()
#
#     def plot_data(self, monthly_data, title=""):
#
#         self.ax1.clear()
#         self.ax2.clear()
#
#         if not monthly_data:
#             self.draw()
#             return
#
#         zones = []
#         qtys = []
#         fails = []
#         yields = []
#
#         for row in monthly_data:
#
#             zones.append(row[0])
#
#             qtys.append(int(row[1] or 0))
#             fails.append(int(row[3] or 0))
#
#             yields.append(
#                 float(str(row[4]).replace("%", ""))
#             )
#
#         # ==============================
#         # FAIL BAR
#         # ==============================
#         bars = self.ax1.bar(
#             zones,
#             fails,
#             width=0.45,
#             color="tomato",
#             label="Fail"
#         )
#
#         # ==============================
#         # IN AREA
#         # ==============================
#         self.ax1.fill_between(
#             zones,
#             qtys,
#             alpha=0.35,
#             color="#AFC6D9",
#             edgecolor="#6B9CC8",
#             linewidth=1.2,
#             label="In"
#         )
#
#         # ==============================
#         # YIELD LINE
#         # ==============================
#         self.ax2.plot(
#             zones,
#             yields,
#             marker="o",
#             linewidth=2.5,
#             color="green",
#             label="Yield"
#         )
#
#         # ==============================
#         # LABEL FAIL
#         # ==============================
#         for bar in bars:
#
#             height = bar.get_height()
#
#             self.ax1.annotate(
#                 f"{int(height)}",
#                 (bar.get_x() + bar.get_width() / 2, height),
#                 textcoords="offset points",
#                 xytext=(0, 3),
#                 ha="center",
#                 fontsize=8
#             )
#
#         # ==============================
#         # LABEL YIELD
#         # ==============================
#         for x, y in zip(zones, yields):
#
#             self.ax2.annotate(
#                 f"{y:.2f}%",
#                 (x, y),
#                 textcoords="offset points",
#                 xytext=(0, 8),
#                 ha="center",
#                 fontsize=8,
#                 color="green"
#             )
#
#         # ==============================
#
#         self.ax1.set_ylim(0, 1000)
#
#         self.ax1.yaxis.set_major_locator(
#             MultipleLocator(200)
#         )
#
#         # ==============================
#         # RIGHT Y AXIS (98 - 100 STEP 0.2)
#         # ==============================
#         self.ax2.set_ylim(98, 100)
#         self.ax2.yaxis.set_major_locator(MultipleLocator(0.5))
#
#         self.ax2.yaxis.set_major_formatter(
#             FuncFormatter(lambda x, pos: f"{x:.1f}%")
#         )
#
#         # ==============================
#         # TITLE
#         # ==============================
#         self.ax1.set_title(title, fontsize=11, fontweight="bold")
#
#         self.ax1.set_ylabel("")
#         self.ax2.set_ylabel("")
#
#         # ==============================
#         # GRID
#         # ==============================
#         self.ax1.grid(
#             axis="y",
#             linestyle="--",
#             linewidth=0.8,
#             alpha=0.35,
#             color="#C8C8C8"
#         )
#
#         self.ax1.set_axisbelow(True)
#
#         # ==============================
#         # REMOVE BORDER
#         # ==============================
#         for ax in [self.ax1, self.ax2]:
#             ax.spines["top"].set_visible(False)
#             ax.spines["left"].set_visible(False)
#             ax.spines["right"].set_visible(False)
#             ax.spines["bottom"].set_visible(False)
#
#         # ==============================
#         # REMOVE TICKS
#         # ==============================
#         self.ax1.tick_params(axis="both", which="both", length=0)
#         self.ax2.tick_params(axis="both", which="both", length=0)
#
#         # ==============================
#         # LEGEND
#         # ==============================
#         h1, l1 = self.ax1.get_legend_handles_labels()
#         h2, l2 = self.ax2.get_legend_handles_labels()
#
#         self.ax1.legend(
#             h1 + h2,
#             l1 + l2,
#             loc="upper center",
#             bbox_to_anchor=(0.5, 1.35),
#             ncol=3,
#             frameon=False
#         )
#
#         self.draw()

# from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
# from matplotlib.figure import Figure
# from matplotlib.ticker import MultipleLocator, FuncFormatter
# import time
#
# class HandlerZoneChart(FigureCanvasQTAgg):
#
#     def __init__(self):
#
#         self.fig = Figure(
#             figsize=(5, 3),
#             dpi=100
#         )
#
#         super().__init__(self.fig)
#
#         self.ax1 = self.fig.add_subplot(111)
#         self.ax2 = self.ax1.twinx()
#
#         self.fig.subplots_adjust(
#             left=0.08,
#             right=0.92,
#             top=0.75,
#             bottom=0.18
#         )
#
#     def clear_chart(self):
#
#         self.ax1.clear()
#         self.ax2.clear()
#         self.draw()
#
#     def plot_data(self, monthly_data, title=""):
#
#         # ==========================================
#         # CLEAR
#         # ==========================================
#         start = time.perf_counter()
#
#         self.ax1.clear()
#         self.ax2.clear()
#
#         print(f"Clear               : {time.perf_counter() - start:.3f}s")
#
#         if not monthly_data:
#             start = time.perf_counter()
#             self.draw()
#             print(f"Draw(empty)         : {time.perf_counter() - start:.3f}s")
#             return
#
#         # ==========================================
#         # PREPARE DATA
#         # ==========================================
#         start = time.perf_counter()
#
#         zones = []
#         qtys = []
#         fails = []
#         yields = []
#
#         for row in monthly_data:
#             zones.append(row[0])
#
#             qtys.append(int(row[1] or 0))
#             fails.append(int(row[3] or 0))
#
#             yields.append(
#                 float(str(row[4]).replace("%", ""))
#             )
#
#         print(f"Prepare Data        : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # FAIL BAR
#         # ==========================================
#         start = time.perf_counter()
#
#         bars = self.ax1.bar(
#             zones,
#             fails,
#             width=0.45,
#             color="tomato",
#             label="Fail"
#         )
#
#         print(f"Bar                 : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # IN AREA
#         # ==========================================
#         start = time.perf_counter()
#
#         self.ax1.fill_between(
#             zones,
#             qtys,
#             alpha=0.35,
#             color="#AFC6D9",
#             edgecolor="#6B9CC8",
#             linewidth=1.2,
#             label="In"
#         )
#
#         print(f"Fill Between        : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # YIELD LINE
#         # ==========================================
#         start = time.perf_counter()
#
#         self.ax2.plot(
#             zones,
#             yields,
#             marker="o",
#             linewidth=2.5,
#             color="green",
#             label="Yield"
#         )
#
#         print(f"Plot Line           : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # LABEL FAIL
#         # ==========================================
#         start = time.perf_counter()
#
#         for bar in bars:
#             height = bar.get_height()
#
#             self.ax1.annotate(
#                 f"{int(height)}",
#                 (bar.get_x() + bar.get_width() / 2, height),
#                 textcoords="offset points",
#                 xytext=(0, 3),
#                 ha="center",
#                 fontsize=8
#             )
#
#         print(f"Annotate Fail       : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # LABEL YIELD
#         # ==========================================
#         start = time.perf_counter()
#
#         for x, y in zip(zones, yields):
#             self.ax2.annotate(
#                 f"{y:.2f}%",
#                 (x, y),
#                 textcoords="offset points",
#                 xytext=(0, 8),
#                 ha="center",
#                 fontsize=8,
#                 color="green"
#             )
#
#         print(f"Annotate Yield      : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # AXIS
#         # ==========================================
#         start = time.perf_counter()
#
#         self.ax1.set_ylim(0, 10000)
#
#         self.ax1.yaxis.set_major_locator(
#             MultipleLocator(2000)
#         )
#
#         self.ax2.set_ylim(98, 100)
#
#         self.ax2.yaxis.set_major_locator(
#             MultipleLocator(0.5)
#         )
#
#         self.ax2.yaxis.set_major_formatter(
#             FuncFormatter(lambda x, pos: f"{x:.1f}%")
#         )
#
#         print(f"Axis                : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # TITLE
#         # ==========================================
#         start = time.perf_counter()
#
#         self.ax1.set_title(
#             title,
#             fontsize=11,
#             fontweight="bold"
#         )
#
#         self.ax1.set_ylabel("")
#         self.ax2.set_ylabel("")
#
#         print(f"Title               : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # GRID
#         # ==========================================
#         start = time.perf_counter()
#
#         self.ax1.grid(
#             axis="y",
#             linestyle="--",
#             linewidth=0.8,
#             alpha=0.35,
#             color="#C8C8C8"
#         )
#
#         self.ax1.set_axisbelow(True)
#
#         print(f"Grid                : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # BORDER
#         # ==========================================
#         start = time.perf_counter()
#
#         for ax in [self.ax1, self.ax2]:
#             ax.spines["top"].set_visible(False)
#             ax.spines["left"].set_visible(False)
#             ax.spines["right"].set_visible(False)
#             ax.spines["bottom"].set_visible(False)
#
#         print(f"Border              : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # TICKS
#         # ==========================================
#         start = time.perf_counter()
#
#         self.ax1.tick_params(
#             axis="both",
#             which="both",
#             length=0
#         )
#
#         self.ax2.tick_params(
#             axis="both",
#             which="both",
#             length=0
#         )
#
#         print(f"Ticks               : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # LEGEND
#         # ==========================================
#         start = time.perf_counter()
#
#         h1, l1 = self.ax1.get_legend_handles_labels()
#         h2, l2 = self.ax2.get_legend_handles_labels()
#
#         self.ax1.legend(
#             h1 + h2,
#             l1 + l2,
#             loc="upper center",
#             bbox_to_anchor=(0.5, 1.35),
#             ncol=3,
#             frameon=False
#         )
#
#         print(f"Legend              : {time.perf_counter() - start:.3f}s")
#
#         # ==========================================
#         # DRAW
#         # ==========================================
#         start = time.perf_counter()
#
#         self.draw_idle()
#
#         print(f"Draw                : {time.perf_counter() - start:.3f}s")


###TOI UU LAI CAU TRUC
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.ticker import MultipleLocator, FuncFormatter


class HandlerZoneChartDaily(FigureCanvasQTAgg):

    def __init__(self):

        self.fig = Figure(
            figsize=(5, 3),
            dpi=100
        )

        super().__init__(self.fig)

        self.ax1 = self.fig.add_subplot(111)
        self.ax2 = self.ax1.twinx()

        self.fig.subplots_adjust(
            left=0.08,
            right=0.92,
            top=0.75,
            bottom=0.18
        )

        self.zones = ["A", "B", "C", "D", "E", "F"]

        self._init_chart()

    # =====================================================
    # CREATE ARTIST ONLY ONE TIME
    # =====================================================

    def _init_chart(self):

        qtys = [0] * 6
        fails = [0] * 6
        yields = [0] * 6

        # FAIL BAR
        self.bars = self.ax1.bar(
            self.zones,
            fails,
            width=0.45,
            color="tomato",
            label="Fail"
        )

        # IN AREA
        self.area = self.ax1.fill_between(
            self.zones,
            qtys,
            alpha=0.35,
            color="#AFC6D9",
            edgecolor="#6B9CC8",
            linewidth=1.2,
            label="In"
        )

        # YIELD LINE
        (self.line,) = self.ax2.plot(
            self.zones,
            yields,
            marker="o",
            linewidth=2.5,
            color="green",
            label="Yield"
        )

        # FAIL LABEL
        self.fail_labels = []

        for bar in self.bars:

            text = self.ax1.text(
                bar.get_x() + bar.get_width() / 2,
                0,
                "0",
                ha="center",
                fontsize=8
            )

            self.fail_labels.append(text)

        # YIELD LABEL
        self.yield_labels = []

        for zone in self.zones:

            text = self.ax2.text(
                zone,
                0,
                "0%",
                ha="center",
                fontsize=8,
                color="green"
            )

            self.yield_labels.append(text)

        # AXIS

        self.ax1.set_ylim(0, 1000)

        self.ax1.yaxis.set_major_locator(
            MultipleLocator(200)
        )

        self.ax2.set_ylim(98, 100)

        self.ax2.yaxis.set_major_locator(
            MultipleLocator(0.5)
        )

        self.ax2.yaxis.set_major_formatter(
            FuncFormatter(
                lambda x, pos: f"{x:.1f}%"
            )
        )

        self.ax1.grid(
            axis="y",
            linestyle="--",
            linewidth=0.8,
            alpha=0.35,
            color="#C8C8C8"
        )

        self.ax1.set_axisbelow(True)

        for ax in (self.ax1, self.ax2):

            ax.spines["top"].set_visible(False)
            ax.spines["left"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.spines["bottom"].set_visible(False)

            ax.tick_params(
                axis="both",
                which="both",
                length=0
            )

        h1, l1 = self.ax1.get_legend_handles_labels()
        h2, l2 = self.ax2.get_legend_handles_labels()

        self.ax1.legend(
            h1 + h2,
            l1 + l2,
            loc="upper center",
            bbox_to_anchor=(0.5, 1.35),
            ncol=3,
            frameon=False
        )

    # =====================================================

    def clear_chart(self):

        self.plot_data([])

    # =====================================================

    def plot_data(
            self,
            monthly_data,
            title=""
    ):

        qtys = [0] * 6
        fails = [0] * 6
        yields = [0] * 6

        for i, row in enumerate(monthly_data):

            qtys[i] = int(row[1] or 0)
            fails[i] = int(row[3] or 0)

            yields[i] = float(
                str(row[4]).replace("%", "")
            )

        # -----------------------------
        # UPDATE BAR
        # -----------------------------

        for bar, value in zip(
                self.bars,
                fails
        ):

            bar.set_height(value)

        # -----------------------------
        # UPDATE AREA
        # -----------------------------

        self.area.remove()

        self.area = self.ax1.fill_between(
            self.zones,
            qtys,
            alpha=0.35,
            color="#AFC6D9",
            edgecolor="#6B9CC8",
            linewidth=1.2
        )

        # -----------------------------
        # UPDATE LINE
        # -----------------------------

        self.line.set_data(
            self.zones,
            yields
        )

        # -----------------------------
        # UPDATE FAIL LABEL
        # -----------------------------

        for bar, label in zip(
                self.bars,
                self.fail_labels
        ):

            h = bar.get_height()

            label.set_position(
                (
                    bar.get_x() + bar.get_width() / 2,
                    h + 80
                )
            )

            label.set_text(
                str(int(h))
            )

        # -----------------------------
        # UPDATE YIELD LABEL
        # -----------------------------

        for zone, value, label in zip(
                self.zones,
                yields,
                self.yield_labels
        ):

            label.set_position(
                (
                    zone,
                    value + 0.05
                )
            )

            label.set_text(
                f"{value:.2f}%"
            )

        self.ax1.set_title(
            title,
            fontsize=11,
            fontweight="bold"
        )

        self.draw_idle()