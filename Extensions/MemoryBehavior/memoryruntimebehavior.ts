/*
 * GDevelop - Memory Behavior Extension
 * Copyright (c) 2023 Jules
 * This project is released under the MIT License.
 */

namespace gdjs {
  export class MemoryRuntimeBehavior extends gdjs.RuntimeBehavior {
    _memories: gdjs.VariablesContainer;

    constructor(
      instanceContainer: gdjs.RuntimeInstanceContainer,
      behaviorData,
      owner: gdjs.RuntimeObject
    ) {
      super(instanceContainer, behaviorData, owner);
      this._memories = new gdjs.VariablesContainer();
    }

    override updateFromBehaviorData(oldBehaviorData, newBehaviorData): boolean {
      return true;
    }

    addMemory(name: string, value: any) {
      this._memories.get(name).from(value);
    }

    removeMemory(name: string) {
      this._memories.remove(name);
    }

    hasMemory(name: string): boolean {
      return this._memories.has(name);
    }

    getMemory(name: string) {
      return this._memories.get(name);
    }
  }
  gdjs.registerBehavior(
    'MemoryBehavior::MemoryBehavior',
    gdjs.MemoryRuntimeBehavior
  );
}
