import os
import time_series_visualizer as tsv


def test_line_plot():
    print("Testing draw_line_plot()...")
    fig = tsv.draw_line_plot()
    assert fig is not None, "Line plot not returned."
    assert os.path.exists("line_plot.png"), "line_plot.png was not created."
    print("✓ Line plot OK")


def test_bar_plot():
    print("Testing draw_bar_plot()...")
    fig = tsv.draw_bar_plot()
    assert fig is not None, "Bar plot not returned."
    assert os.path.exists("bar_plot.png"), "bar_plot.png was not created."
    print("✓ Bar plot OK")


def test_box_plot():
    print("Testing draw_box_plot()...")
    fig = tsv.draw_box_plot()
    assert fig is not None, "Box plot not returned."
    assert os.path.exists("box_plot.png"), "box_plot.png was not created."
    print("✓ Box plot OK")


if __name__ == "__main__":
    print("\nRunning deployment tests...\n")

    try:
        test_line_plot()
        test_bar_plot()
        test_box_plot()
        print("\nALL TESTS PASSED! 🚀")
    except AssertionError as e:
        print("\nTEST FAILED:", e)
