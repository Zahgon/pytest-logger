import os
import sys
import re
import pytest
import logging
import time
import datetime
import argparse
import shutil
from pathlib import Path


def pytest_addhooks(pluginmanager):
    pass


def _late_addoptions(parser, logcfg):
    """Add options to control logger"""
    pass


@pytest.hookimpl(trylast=True)
def pytest_load_initial_conftests(early_config, parser, args):
    pass


def pytest_configure(config):
    pass


class EarlyLoggerPlugin:
    def __init__(self, logcfg):
        self._logcfg = logcfg


class LoggerPlugin:
    def __init__(self, config, logcfg):
        def prepare_logdirlink(path: Path):
            pass

        self._config = config
        self._logdirlinks = [prepare_logdirlink(Path(d)) for d in config.hook.pytest_logger_logdirlink(config=config)]
        self._loggers = _loggers_from_logcfg(logcfg, config.getoption('loggers')) if logcfg._enabled else None
        self._formatter_class = logcfg._formatter_class or DefaultFormatter
        self._logsdir = None
        self._split_by_outcome_subdir = logcfg._split_by_outcome_subdir
        self._split_by_outcome_outcomes = logcfg._split_by_outcome_outcomes

    def logsdir(self):
        pass

    def pytest_runtest_setup(self, item):
        pass

    def pytest_runtest_teardown(self, item, nextitem):
        pass

    @pytest.hookimpl(wrapper=True)
    def pytest_runtest_makereport(self, item, call):
        pass


class LoggerState:
    def __init__(self, item, stdoutloggers, fileloggers, formatter):
        self._put_newlines = bool(item.config.option.capture == 'no' and stdoutloggers)
        self.handlers = _make_handlers(stdoutloggers, fileloggers, item, formatter)
        self.root_enabler = RootEnabler(bool(stdoutloggers and fileloggers))

    def put_newline(self):
        pass

    def on_setup(self):
        pass

    def on_teardown(self):
        pass

    def on_makereport(self):
        pass


class RootEnabler:
    def __init__(self, enabled):
        self._enabled = enabled
        self._root_level = logging.root.level

    def enable(self):
        pass

    def disable(self):
        pass


class Loggers:
    def __init__(self, stdout, file_):
        self.stdout = stdout
        self.file = file_

    def __bool__(self):
        return bool(self.stdout) or bool(self.file)


class LoggerConfig:
    """Configuration of logging to stdout and filesystem."""

    def __init__(self):
        self._enabled = False
        self._loggers = []
        self._formatter_class = None
        self._log_option_default = ''
        self._split_by_outcome_subdir = None
        self._split_by_outcome_outcomes = []

    def add_loggers(self, loggers, stdout_level=logging.NOTSET, file_level=logging.NOTSET):
        """Adds loggers for stdout/filesystem handling.

        Stdout: loggers will log to stdout only when mentioned in `loggers` option. If they're
        mentioned without explicit level, `stdout_level` will be used.

        Filesystem: loggers will log to files at `file_level`.

        :arg loggers: List of logger names.

        :arg stdout_level: Default level at which stdout handlers will pass logs.
           By default: `logging.NOTSET`, which means: pass everything.

        :arg file_level: Level at which filesystem handlers will pass logs.
           By default: `logging.NOTSET`, which means: pass everything.
        """
        pass

    def set_formatter_class(self, formatter_class):
        """Sets the `logging.Formatter` class to be used by all loggers.

        :arg formatter_class: The `logging.Formatter` class
        """
        pass

    def set_log_option_default(self, value):
        """ Sets default value of `log` option."""
        pass

    def split_by_outcome(self, outcomes=None, subdir='by_outcome'):
        """Makes a directory inside main logdir where logs are further split by test outcome

        :param outcomes: list of test outcomes to be handled (failed/passed/skipped)
        :param subdir: name for the subdirectory in main log directory
        """
        pass


class LoggerHookspec:
    def pytest_logger_config(self, logger_config):
        """ called before cmdline options parsing. Accepts terse configuration
        of both stdout and file logging, adds cmdline options to manipulate
        stdout logging. Cannot be used together with \\*loggers hooks.

        :arg logger_config: instance of :py:class:`LoggerConfig`, allows
           setting loggers for stdout and file handling and their levels.
        """

    def pytest_logger_stdoutloggers(self, item):
        """ called before testcase setup. If implemented, given loggers
        will emit their output to terminal output. Cannot be used together with
        logger_config hook.

        :arg item: test item for which handlers are to be setup.

        :return list: List should contain logger name strings
                      or tuples with logger name string and logging level.
        """

    def pytest_logger_fileloggers(self, item):
        """ called before testcase setup. If implemented, given loggers
        will emit their output to files within logs temporary directory.
        Cannot be used together with logger_config hook.

        :arg item: test item for which handlers are to be setup.

        :return list: List should contain logger name strings
                      or tuples with logger name string and logging level.
        """

    def pytest_logger_logdirlink(self, config):
        """ called after cmdline options parsing.
        If implemented, symlink to logs directory will be created.

        :arg config: pytest config object, holds e.g. options

        :return string: Path of requested link to logs directory.
                        When relative, it's relative to pytest session rootdir
        """

    @pytest.hookspec(firstresult=True)
    def pytest_logger_logsdir(self, config):
        """ called after cmdline options parsing.
        If implemented, place logs into the location returned. This is similar
        to using --logger-logsdir or the logger_logsdir ini option, but will
        only be used if those are not.

        Additionally, if multiple implementations of this hook are found, only
        the first non-None value will be used.

        :arg config: pytest config object, holds e.g. options

        :return string: Absolute path of logs directory.
        """


class DefaultFormatter(logging.Formatter):
    short_level_names = {
        logging.FATAL: 'ftl',
        logging.ERROR: 'err',
        logging.WARN: 'wrn',
        logging.INFO: 'inf',
        logging.DEBUG: 'dbg',
    }

    format_string = '%(asctime)s %(levelshortname)s %(name)s: %(message)s'

    def __init__(self):
        logging.Formatter.__init__(self, DefaultFormatter.format_string)
        self._start = time.time()

    def formatTime(self, record, datefmt=None):
        pass

    def format(self, record):
        pass


@pytest.fixture
def logdir(request):
    """ Return a path to log directory for the test function """
    pass


def _sanitize_nodeid(node_id):
    pass


def _sanitize_level(level, raises=True):
    pass


def _refresh_link(source, link_name):
    pass


def _make_logsdir_tmpdir(tmpdirhandler):
    pass


def _make_logsdir_dir(dstname):
    pass


def _make_logdir(item):
    pass


def _enable(handlers):
    pass


def _disable(handlers):
    pass


def _log_option_parser(loggers):
    pass


def _loggers_from_logcfg(logcfg, logopt):
    pass


def _loggers_from_hooks(item):
    pass


def _choose_loggers(config_loggers, hook_loggers):
    pass


def _make_handlers(stdoutloggers, fileloggers, item, formatter):
    pass


def _make_stdout_handlers(loggers, fmt):
    pass


def _make_file_handlers(loggers, fmt, logdir):
    pass
