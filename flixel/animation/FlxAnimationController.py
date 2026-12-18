from flixel import FlxG
from flixel import FlxSprite
from flixel.graphic.frames import FlxFrame
from flixel.util import FlxDestroyUtil
from flixel.util.FlxSignal import FlxSignal
from typing import Callable

class FlxAnimationController:
  def __init__(self):
    self._curAnim: FlxAnimation = None
    self._frameIndex: int = -1
    self._frameName: str = None
    self._name: str = None
    self._paused: bool = False
    self._finished: bool = False
    self._numFrames: int = None
    self.callback: Callable[[str, int, int], None] | None = None
    self.finishCallback: Callable[[str], None] | None = None
    self.onFrameChange: FlxSignal = FlxSignal()
