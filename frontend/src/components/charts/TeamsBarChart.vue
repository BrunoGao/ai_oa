<template>
  <BaseChart :option="chartOption" :height="height" />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from './BaseChart.vue'

const props = defineProps({
  height: {
    type: String,
    default: '320px'
  }
})

const chartOption = computed(() => ({
  tooltip: {
    trigger: 'axis',
    axisPointer: {
      type: 'shadow',
      shadowStyle: {
        color: 'rgba(139, 92, 246, 0.15)'
      }
    },
    backgroundColor: 'rgba(15, 23, 42, 0.95)',
    borderColor: 'rgba(139, 92, 246, 0.3)',
    borderWidth: 1,
    textStyle: {
      color: '#e5e7eb',
      fontSize: 13
    },
    padding: 12,
    borderRadius: 8,
    shadowBlur: 10,
    shadowColor: 'rgba(0, 0, 0, 0.3)'
  },
  grid: {
    left: '8%',
    right: '3%',
    bottom: '8%',
    top: '8%',
    containLabel: true
  },
  xAxis: {
    type: 'category',
    data: ['Frontend', 'Backend', 'DevOps', 'Design', 'QA', 'Product'],
    axisLine: {
      lineStyle: {
        color: 'rgba(255, 255, 255, 0.1)'
      }
    },
    axisTick: {
      show: false
    },
    axisLabel: {
      color: 'rgba(255, 255, 255, 0.6)',
      fontSize: 11,
      fontFamily: 'Inter, sans-serif',
      rotate: 0
    }
  },
  yAxis: {
    type: 'value',
    axisLine: {
      show: false
    },
    axisTick: {
      show: false
    },
    splitLine: {
      lineStyle: {
        color: 'rgba(255, 255, 255, 0.05)',
        type: 'dashed'
      }
    },
    axisLabel: {
      color: 'rgba(255, 255, 255, 0.4)',
      fontSize: 11,
      fontFamily: 'Inter, sans-serif'
    }
  },
  series: [
    {
      name: 'Team Members',
      type: 'bar',
      data: [
        { value: 18, itemStyle: { color: { type: 'linear', x: 0, y: 0, x2: 0, y2: 1, colorStops: [{ offset: 0, color: '#06b6d4' }, { offset: 1, color: '#0891b2' }] } } },
        { value: 22, itemStyle: { color: { type: 'linear', x: 0, y: 0, x2: 0, y2: 1, colorStops: [{ offset: 0, color: '#8b5cf6' }, { offset: 1, color: '#7c3aed' }] } } },
        { value: 12, itemStyle: { color: { type: 'linear', x: 0, y: 0, x2: 0, y2: 1, colorStops: [{ offset: 0, color: '#ec4899' }, { offset: 1, color: '#db2777' }] } } },
        { value: 15, itemStyle: { color: { type: 'linear', x: 0, y: 0, x2: 0, y2: 1, colorStops: [{ offset: 0, color: '#f59e0b' }, { offset: 1, color: '#d97706' }] } } },
        { value: 10, itemStyle: { color: { type: 'linear', x: 0, y: 0, x2: 0, y2: 1, colorStops: [{ offset: 0, color: '#10b981' }, { offset: 1, color: '#059669' }] } } },
        { value: 14, itemStyle: { color: { type: 'linear', x: 0, y: 0, x2: 0, y2: 1, colorStops: [{ offset: 0, color: '#6366f1' }, { offset: 1, color: '#4f46e5' }] } } }
      ],
      itemStyle: {
        borderRadius: [8, 8, 0, 0],
        shadowBlur: 12,
        shadowColor: 'rgba(139, 92, 246, 0.4)',
        shadowOffsetY: 4
      },
      barWidth: '50%',
      emphasis: {
        itemStyle: {
          shadowBlur: 20,
          shadowColor: 'rgba(139, 92, 246, 0.6)',
          shadowOffsetY: 6
        }
      },
      label: {
        show: true,
        position: 'top',
        color: 'rgba(255, 255, 255, 0.8)',
        fontSize: 12,
        fontWeight: 'bold',
        fontFamily: 'JetBrains Mono, monospace'
      }
    }
  ]
}))
</script>
