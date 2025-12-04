/**
 * GDevelop - Cooldown Behavior Extension
 * Copyright (c) 2023 Jules
 * This project is released under the MIT License.
 */
#pragma once

#include <vector>
#include "GDCore/Project/Behavior.h"
#include "GDCore/Project/Object.h"
namespace gd {
class SerializerElement;
class Project;
}  // namespace gd

/**
 * \brief Adds a cooldown to an object.
 */
class GD_EXTENSION_API CooldownBehavior : public gd::Behavior {
 public:
  CooldownBehavior() {};
  virtual ~CooldownBehavior(){};
  virtual Behavior* Clone() const override { return new CooldownBehavior(*this); }

#if defined(GD_IDE_ONLY)
  virtual std::map<gd::String, gd::PropertyDescriptor> GetProperties(
      const gd::SerializerElement& behaviorContent) const override;
  virtual bool UpdateProperty(gd::SerializerElement& behaviorContent,
                              const gd::String& name,
                              const gd::String& value) override;
#endif

  virtual void InitializeContent(
      gd::SerializerElement& behaviorContent) override;
};
