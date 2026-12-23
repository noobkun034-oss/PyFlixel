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
    self.onFrameChange: FlxTypedSignal[Callable[[str, int, int], None]] = FlxTypedSignal()
    self.onFinish: FlxTypedSignal[Callable[[str], None]] = FlxTypedSignal()
    self.onLoop: FlxTypedSignal[Callable[[str], None]] = FlxTypedSignal()
    self.timeScale: float = 1.0
    self._sprite: FlxSprite = None
    self._curAnim: FlxAnimation = None
    self._animations: dict [str, FlxAnimation] = {}
    self._prerotated: FlxPrerotatedAnimation = None

  def new(sprite: FlxSprite):
    self._sprite = sprite
  
  def update(elapsed: float):
    if not self._curAnim == None:
      _curAnim.update(elapsed * (self.timeScale * FlxG.animationTimeScale))
    else if not self._prerotated == None:
      self._prerotated.angle = self._sprite.angle

  def copyFrom(controller: FlxAnimationController) -> FlxAnimationController:
    destroyAnimations()
    for anim in self._animations:
      add(anim.name, anim.frames, anim.frameRate, anim.looped, anim.flipX, anim.flipY)
    if not self._prerotated == null:
      
