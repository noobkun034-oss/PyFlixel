
from flixel import FlxG

class FlxAnimation(FlxBaseAnimation):
  def __init__(self, parent, name):
    self._frameRate = 0.0
    self._curFrame = 0
    self.frames = []
    self._finished = True
    self.paused = True
    self.looped = True
    self.loopPoint = 0
    self._reversed = False
    self.flipX = False
    self.flipY = False
    self.timeScale = 1.0
    self._frameTimer = 0
    self._numFrames = 0
    super().__init__(parent, name)

  @property
  def frameRate(self):
    return self._frameRate

  @frameRate.setter
  def frameRate(self, value: float):
    self._frameRate = value
    self.frame_duration = (1.0 / value if value > 0 else 0)

  @property
  def curFrame(self):
    return self._curFrame

  @curFrame.setter
  def curFrame(self, value):
    maxFrameIndex = self._numFrames - 1
    tempFrame = (maxFrameIndex - value) if self._reversed else value
    if tempFrame >= 0:
      if (not self.looped and tempFrame > maxFrameIndex):
        self._finished = True
        self._curFrame = 0 if self._reversed else maxFrameIndex
      else:
        self._curFrame = value
    else:
      self._curFrame = FlxG.random.int(0, maxFrameIndex)
    curIndex = self.frames[self._curFrame]
    if self._finished and self.parent is not None:
      self.parent.fireFinishCallback(self.name)

  @property
  def numFrames(self):
    return len(self.frames)

  @property
  def finished(self):
    return self._finished

  def destroy(self):
    self.frames = None
    self.name = None
    super().destroy()

  def play(self, Force: bool = False, Reversed: bool = False, Frame: int = 0) -> None:
    if (not Force and not self._finished and self._reversed == Reversed):
      self.paused = False
      return
    self._reversed = Reversed
    self.paused = False
    self._frameTimer = 0
    self._finished = self.frame_duration == 0
    maxFrameIndex = self._numFrames - 1
    if Frame < 0:
      self.curFrame = FlxG.random.int(0, maxFrameIndex)
    else:
      if Frame > maxFrameIndex:
        Frame = maxFrameIndex
      if self._reversed:
        Frame = maxFrameIndex - Frame
      self.curFrame = Frame
    if self._finished and self.parent is not None:
      self.parent.fireFinishCallback(self.name)

  def restart(self):
    self.play(True, self._reversed)

  def stop(self):
    self._finished = True
    self.paused = True

  def reset(self):
    self.stop()
    self._curFrame = (self._numFrames - 1) if self._reversed else 0

  def finish(self):
    self.stop()
    self._curFrame = 0 if self._reversed else (self._numFrames - 1)

  def pause(self):
    self.paused = True

  def resume(self):
    self.paused = False

  def reversed(self):
    self._reversed = not self._reversed

  def update(self, elapsed: float):
    curFrameDuration = self.getCurrentFrameDuration()

    if (curFrameDuration == 0 or self._finished or self.paused):
      return
    self._frameTimer += elapsed * self.timeScale
    while (self._frameTimer > curFrameDuration and not self._finished):
      self._frameTimer -= curFrameDuration
      if self._reversed:
        if (self.looped and self._curFrame == self.loopPoint):
          self._curFrame = self._numFrames - 1
          self.parent.fireLoopCallback(self.name)
        else:
          self._curFrame -= 1
      else:
        if (self.looped and self._curFrame == self._numFrames - 1):
          self._curFrame = self.loopPoint
          self.parent.fireLoopCallback(self.name)
        else:
          self._curFrame += 1
      if self._finished:
        break
      curFrameDuration = self.getCurrentFrameDuration()

  def getCurrentFrameDuration(self):
    cur_frame_duration = self.parent.get_frame_duration(
      self.frames[self._curFrame]
    )
    return cur_frame_duration if cur_frame_duration > 0 else self.frame_duration

  def clone(self, newParent: FlxAnimationController) -> FlxAnimation:
    return FlxAnimation(newParent, self.name)
