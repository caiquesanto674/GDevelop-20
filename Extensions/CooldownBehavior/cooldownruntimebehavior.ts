/*
 * GDevelop - Cooldown Behavior Extension
 * Copyright (c) 2023 Jules
 * This project is released under the MIT License.
 */

namespace gdjs {
  export class CooldownRuntimeBehavior extends gdjs.RuntimeBehavior {
    _duration: float;
    _turnBased: boolean;
    _cooldownActive: boolean = false;
    _startTime: float = 0;
    _startTurn: integer = 0;

    constructor(
      instanceContainer: gdjs.RuntimeInstanceContainer,
      behaviorData,
      owner: gdjs.RuntimeObject
    ) {
      super(instanceContainer, behaviorData, owner);
      this._duration = behaviorData.duration;
      this._turnBased = behaviorData.turnBased;
    }

    override updateFromBehaviorData(oldBehaviorData, newBehaviorData): boolean {
      if (oldBehaviorData.duration !== newBehaviorData.duration) {
        this._duration = newBehaviorData.duration;
      }
      if (oldBehaviorData.turnBased !== newBehaviorData.turnBased) {
        this._turnBased = newBehaviorData.turnBased;
      }
      return true;
    }

    override doStepPreEvents(instanceContainer: gdjs.RuntimeInstanceContainer) {
      if (this._cooldownActive) {
        if (this._turnBased) {
          if (
            instanceContainer.getScene().getTimeManager().getTurn() -
              this._startTurn >=
            this._duration
          ) {
            this._cooldownActive = false;
          }
        } else {
          if (
            instanceContainer.getScene().getTimeManager().getTimeFromStart() -
              this._startTime >=
            this._duration * 1000
          ) {
            this._cooldownActive = false;
          }
        }
      }
    }

    startCooldown(instanceContainer: gdjs.RuntimeInstanceContainer) {
      this._cooldownActive = true;
      if (this._turnBased) {
        this._startTurn = instanceContainer.getScene().getTimeManager().getTurn();
      } else {
        this._startTime = instanceContainer.getScene().getTimeManager().getTimeFromStart();
      }
    }

    stopCooldown() {
      this._cooldownActive = false;
    }

    isCooldownActive(): boolean {
      return this._cooldownActive;
    }
  }
  gdjs.registerBehavior(
    'CooldownBehavior::CooldownBehavior',
    gdjs.CooldownRuntimeBehavior
  );
}
