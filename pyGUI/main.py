import sys

from application.application import VisualizerApplication


def main():
    application = VisualizerApplication(sys.argv)
    sys.exit(application.run())


if __name__ == "__main__":
    main()